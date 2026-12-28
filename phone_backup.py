"""Android Photo Backup: copies photos, videos and documents from a phone over USB and checks every file.

  phone_backup.py list                      what is on the phone, folder by folder
  phone_backup.py copy --to E:\\Phone        copies and verifies; run it again to continue or to add new files
  phone_backup.py verify --to E:\\Phone      reads the copies again and compares them with the phone's checksums

It never deletes, renames or changes your files on the phone.
"""
import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

FOLDERS = ("DCIM", "Pictures", "Movies", "Download", "Documents", "Recordings", "Music", "Android/media/com.whatsapp")
STATE = "_phone_backup.tsv"      # md5, size, mtime, local path, phone path
REPORT = "_phone_backup.csv"
INCOMING = "_incoming"
LIST = "/data/local/tmp/phone_backup_list.txt"
BATCH = 1500
WAIT = 5


def find_adb():
    if os.environ.get("PHONE_BACKUP_ADB"):
        return json.loads(os.environ["PHONE_BACKUP_ADB"])   # used by the tests
    here = Path(sys.executable if getattr(sys, "frozen", False) else __file__).resolve().parent
    local = here / "platform-tools" / "adb.exe"
    exe = str(local) if local.exists() else shutil.which("adb")
    if not exe:
        winget = Path(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages"))
        exe = next((str(p) for p in winget.glob("Google.PlatformTools*/platform-tools/adb.exe")), None)
    return [exe] if exe else sys.exit("adb not found. Install it with:  winget install Google.PlatformTools")


def quote(s):
    return "'" + s.replace("'", "'\\''") + "'"


class Phone:
    def __init__(self, serial=None):
        self.adb = find_adb()
        out = subprocess.run([*self.adb, "devices"], capture_output=True, text=True).stdout
        found = [l.split("\t") for l in out.splitlines() if "\t" in l]
        if serial:
            found = [f for f in found if f[0] == serial]
        if not found:
            sys.exit("No phone found. Turn on USB debugging, use a data cable and unlock the phone.")
        if len(found) > 1:
            sys.exit("More than one phone. Choose one with --serial: " + ", ".join(f[0] for f in found))
        if found[0][1] != "device":
            sys.exit(f"The phone says '{found[0][1]}'. Unlock it and accept the USB debugging question.")
        self.serial = found[0][0]
        self.adb += ["-s", self.serial]

    def ready(self):
        return subprocess.run([*self.adb, "get-state"], capture_output=True, text=True).stdout.strip() == "device"

    def run(self, *args):
        """Runs adb. If the cable comes out, waits for the phone and tries again."""
        while True:
            r = subprocess.run([*self.adb, *args], capture_output=True)
            if r.returncode == 0 or self.ready():
                return r
            print("  Phone disconnected. Plug it back in; waiting... (Ctrl+C stops, you can continue later)", flush=True)
            while not self.ready():
                time.sleep(WAIT)
            print("  Phone is back.", flush=True)
            time.sleep(WAIT / 2)

    def files(self, folders):
        """{path under /sdcard: (size, mtime)}"""
        cmd = " ; ".join(f"[ -d {quote('/sdcard/' + f)} ] && find {quote('/sdcard/' + f + '/')} -type f -print0" for f in folders)
        r = self.run("shell", f"( {cmd} ) | xargs -0 -r stat -c '%s|%Y|%n'")
        out, strange = {}, 0
        for line in r.stdout.decode("utf-8", "surrogateescape").replace("\r\n", "\n").splitlines():
            p = line.split("|", 2)
            if len(p) == 3 and p[0].isdigit() and p[1].isdigit() and p[2].startswith("/sdcard/"):
                rel = re.sub("/+", "/", p[2][8:])
                if "/.thumbnails/" not in "/" + rel and "/.trash" not in rel.lower():
                    out[rel] = (int(p[0]), int(p[1]))
            else:
                strange += 1
        if strange:
            print(f"  WARNING: {strange} lines from the phone could not be read (line breaks in file names?). Those files are not copied.")
        return out

    def md5(self, rels):
        out = {}
        for i in range(0, len(rels), BATCH):
            part = rels[i:i + BATCH]
            with tempfile.NamedTemporaryFile("wb", delete=False) as t:
                t.write("".join(f"/sdcard/{r}\0" for r in part).encode("utf-8", "surrogateescape"))
            try:
                self.run("push", t.name, LIST)
            finally:
                os.unlink(t.name)
            r = self.run("shell", f"xargs -0 md5sum < {LIST}")
            for line in r.stdout.decode("utf-8", "surrogateescape").replace("\r\n", "\n").splitlines():
                m = re.match(r"([0-9a-f]{32}) [ *]/sdcard/(.*)", line)
                if m:
                    out[m[2]] = m[1]
            print(f"  checksums on the phone: {min(i + BATCH, len(rels))}/{len(rels)}", flush=True)
        self.run("shell", f"rm -f {LIST}")
        return out


def md5_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(4 << 20), b""):
            h.update(b)
    return h.hexdigest()


def safe(name):
    """A name Windows accepts."""
    s = re.sub(r'[<>:"|?*\\\x00-\x1f\udc80-\udcff]', "_", name)
    if re.fullmatch(r"(con|prn|aux|nul|com\d|lpt\d)(\..*)?", s, re.I):
        s = "_" + s
    return s[:-1] + "_" if s.endswith((" ", ".")) else s


def long(p):
    p = os.path.abspath(p)   # \\?\ allows paths over 260 characters
    return p if os.name != "nt" or p.startswith("\\\\") else "\\\\?\\" + p


def read_state(dest):
    path, out = os.path.join(dest, STATE), {}
    if os.path.exists(path):
        with open(path, encoding="utf-8", errors="surrogateescape") as f:
            for line in f:
                p = line.rstrip("\n").split("\t")
                if len(p) == 5:   # a line cut by a power loss is ignored: that file is copied again
                    out[p[4]] = (p[0], int(p[1]), int(p[2]), p[3])
    return out


def place(dest, rel, md5):
    """Where the file goes. A different file already there is never overwritten: the new one gets a suffix."""
    path = os.path.join(*[safe(s) for s in rel.split("/")])
    for candidate in (path, "{0} ({2}){1}".format(*os.path.splitext(path), md5[:8])):
        full = long(os.path.join(dest, candidate))
        if not os.path.exists(full):
            return candidate, False
        if md5_file(full) == md5:
            return candidate, True
    raise OSError(f"cannot find a free name for {rel}")


def gb(n):
    return f"{n / 1e9:.2f} GB" if n >= 1e8 else f"{n / 1e6:.1f} MB"


def copy(phone, dest, folders, dry):
    files = phone.files(folders)
    state = {} if not os.path.isdir(dest) else read_state(dest)
    def good(rel):
        s = state.get(rel)
        try:
            return bool(s) and s[1:3] == files[rel] and os.path.getsize(long(os.path.join(dest, s[3]))) == s[1]
        except OSError:
            return False
    todo = sorted(r for r in files if not good(r))
    need = sum(files[r][0] for r in todo)
    print(f"On the phone: {len(files)} files, {gb(sum(s for s, _ in files.values()))}. Already copied and verified: {len(files) - len(todo)}. To copy: {len(todo)}, {gb(need)}.")
    drive = dest
    while not os.path.isdir(drive):
        drive = os.path.dirname(drive)
    free = shutil.disk_usage(drive).free
    if need + (1 << 30) > free:
        sys.exit(f"Not enough space: {gb(free)} free on that drive.")
    if dry:
        print("Dry run: nothing was copied.")
        return 0
    os.makedirs(dest, exist_ok=True)
    incoming = os.path.join(dest, INCOMING)
    sums = phone.md5(todo) if todo else {}
    t0, done, copied = time.time(), 0, 0
    with open(os.path.join(dest, STATE), "a", encoding="utf-8", errors="surrogateescape", newline="\n") as log:
        def record(rel, local):
            size, mtime = files[rel]
            state[rel] = (sums[rel], size, mtime, local)
            log.write(f"{sums[rel]}\t{size}\t{mtime}\t{local}\t{rel}\n")
            log.flush()
        for attempt in range(3):
            left = [r for r in todo if r in sums and not good(r)]
            for group in batches(left, files):
                shutil.rmtree(long(incoming), ignore_errors=True)
                os.makedirs(incoming)
                if len(group) == 1:
                    got = {group[0]: os.path.join(incoming, "file")}
                    phone.run("pull", "-a", "/sdcard/" + group[0], got[group[0]])
                else:
                    got = {r: os.path.join(incoming, r.rsplit("/", 1)[1]) for r in group}
                    phone.run("pull", "-a", *["/sdcard/" + r for r in group], incoming)
                for rel, tmp in got.items():
                    done += files[rel][0]
                    if not os.path.exists(long(tmp)) or md5_file(long(tmp)) != sums[rel]:
                        continue   # tried again in the next round
                    local, there = place(dest, rel, sums[rel])
                    if not there:
                        full = long(os.path.join(dest, local))
                        os.makedirs(os.path.dirname(full), exist_ok=True)
                        os.rename(long(tmp), full)
                        os.utime(full, (files[rel][1], files[rel][1]))
                    record(rel, local)
                    copied += 1
                speed = done / max(time.time() - t0, 1)
                print(f"  {gb(done)} of {gb(need)}, {speed / 1e6:.0f} MB/s, about {max(need - done, 0) / max(speed, 1) / 60:.0f} min left", flush=True)
            done = need - sum(files[r][0] for r in todo if not good(r))
    shutil.rmtree(long(incoming), ignore_errors=True)
    bad = [r for r in files if not good(r)]
    with open(os.path.join(dest, REPORT), "w", encoding="utf-8-sig", errors="replace", newline="") as f:
        w = csv.writer(f)
        w.writerow(["phone path", "size", "md5", "status", "copy"])
        for r in sorted(files):
            s = state.get(r)
            w.writerow(["/sdcard/" + r, files[r][0], s[0] if good(r) else "", "OK" if good(r) else "NOT COPIED", s[3] if good(r) else ""])
    print(f"\n{'RED' if bad else 'GREEN'}: {len(files) - len(bad)} of {len(files)} files copied and verified ({copied} now).")
    for r in bad[:30]:
        print(f"  NOT COPIED: {r}" + ("" if r in sums else " (it could not be read on the phone, or it was deleted meanwhile)"))
    if bad:
        print("Do not delete anything from the phone. Run the same command again.")
    return 1 if bad else 0


def batches(rels, files):
    """Files from one folder travel together. adb cannot rename in a batch, so special names go alone."""
    group, folder, length, size = [], None, 0, 0
    seen = set()
    for r in rels:
        d, name = r.rsplit("/", 1)
        if safe(name) != name:
            yield [r]
            continue
        if group and (d != folder or length + len(r) > 20000 or size > 2e9 or name.lower() in seen):
            yield group
            group, length, size, seen = [], 0, 0, set()
        folder = d
        group.append(r)
        seen.add(name.lower())
        length += len(r) + 12
        size += files[r][0]
    if group:
        yield group


def verify(dest):
    state = read_state(dest)
    if not state:
        sys.exit(f"No backup made with this tool in {dest}")
    bad, again = [], []
    for i, (rel, (md5, size, _, local)) in enumerate(sorted(state.items()), 1):
        full = long(os.path.join(dest, local))
        if not os.path.exists(full):
            bad.append(f"MISSING: {local}")
        elif md5_file(full) != md5:
            bad.append(f"CHANGED: {local}")
        if len(bad) > len(again):
            again.append(f"{md5}\t{size}\t-1\t{local}\t{rel}\n")
        if i % 500 == 0:
            print(f"  {i}/{len(state)}", flush=True)
    if again:   # a date that never matches the phone: the next copy brings these files again
        with open(os.path.join(dest, STATE), "a", encoding="utf-8", errors="surrogateescape", newline="\n") as f:
            f.writelines(again)
    print(f"{'RED' if bad else 'GREEN'}: {len(state) - len(bad)} of {len(state)} files are identical to the phone.")
    for b in bad[:50]:
        print("  " + b)
    if bad:
        print("Run copy again with the phone connected. It brings these files again and leaves a changed file where it is.")
    return 1 if bad else 0


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", nargs="?", choices=("list", "copy", "verify"))
    ap.add_argument("--to", metavar="FOLDER", help="the backup folder on the PC")
    ap.add_argument("--folders", help="only these phone folders, separated by commas, for example DCIM,Pictures")
    ap.add_argument("--all", action="store_true", help="everything in the shared storage")
    ap.add_argument("--serial", help="which phone, if more than one is connected")
    ap.add_argument("--dry-run", action="store_true", help="count, but copy nothing")
    a = ap.parse_args(argv)
    ask = not a.command
    if ask:
        print(__doc__)
        a.command = "copy"
        a.to = input("Drag the backup folder here and press Enter: ").strip().strip('"')
    if a.command != "list" and not a.to:
        ap.error("--to is missing")
    dest = os.path.abspath(a.to) if a.to else ""
    if a.command == "verify":
        return verify(dest)
    folders = [""] if a.all else [f.strip().strip("/") for f in a.folders.split(",") if f.strip(" /")] if a.folders else list(FOLDERS)
    phone = Phone(a.serial)
    if a.command == "list":
        total = {}
        for r, (size, _) in phone.files(folders).items():
            k = "/".join(r.split("/")[:2]) if "/" in r.partition("/")[2] else r.split("/")[0]
            n, s = total.get(k, (0, 0))
            total[k] = (n + 1, s + size)
        for k, (n, s) in sorted(total.items(), key=lambda x: -x[1][1]):
            print(f"  {gb(s):>10}  {n:>7} files  {k}")
        return 0
    if ask:
        copy(phone, dest, folders, True)
        if input("Type YES to start, or press Enter to stop: ").strip() != "YES":
            return 0
    return copy(phone, dest, folders, a.dry_run)


if __name__ == "__main__":
    try:
        code = main()
    except KeyboardInterrupt:
        print("\nStopped. Run the same command again to continue.")
        code = 1
    if len(sys.argv) == 1:
        input("Press Enter to close.")
    sys.exit(code)

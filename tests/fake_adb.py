"""A pretend phone for the tests: FAKE_PHONE is its /sdcard. Faults come from the file FAKE_PHONE.faults (JSON)."""
import hashlib, json, os, shutil, sys
from pathlib import Path
root = Path(os.environ["FAKE_PHONE"]); fp = Path(str(root) + ".faults")
faults = json.loads(fp.read_text()) if fp.exists() else {}
a = sys.argv[1:]
if a[:1] == ["-s"]:
    a = a[2:]
def names():   # Windows cannot store names like a:b.jpg, so the test files use %3A
    return {str(p.relative_to(root)).replace("\\", "/").replace("%3A", ":"): p for p in root.rglob("*") if p.is_file()}
def save():
    fp.write_text(json.dumps(faults))
out = sys.stdout.buffer
if a[0] == "devices":
    print(f"List of devices attached\nFAKE1\t{faults.get('state', 'device')}")
elif a[0] == "get-state":
    if faults.get("unplugged", 0) > 0:
        faults["unplugged"] -= 1; save(); sys.exit(1)
    print("device")
elif a[0] == "push":
    shutil.copy(a[1], str(root) + ".list")
elif a[0] == "shell" and "stat -c" in a[1]:
    for r, p in names().items():
        if f"'/sdcard/{r.split('/')[0]}/'" in a[1] or "'/sdcard//'" in a[1]:
            out.write(f"{p.stat().st_size}|{int(p.stat().st_mtime)}|/sdcard/{r}\n".encode())
elif a[0] == "shell" and "md5sum" in a[1]:
    n = names()
    for r in Path(str(root) + ".list").read_bytes().decode().split("\0"):
        if r[8:] in n:
            out.write(f"{hashlib.md5(n[r[8:]].read_bytes()).hexdigest()}  {r}\n".encode())
elif a[0] == "shell" and a[1].startswith("rm -f /data/local/tmp/"):
    pass
elif a[0] == "pull":
    if faults.get("cable"):
        faults["cable"] = False; faults["unplugged"] = 2; save(); sys.exit(1)
    n, dst = names(), Path(a[-1])
    for r in a[2:-1]:
        data = n[r[8:]].read_bytes()
        if r[8:] in faults.get("corrupt", {}) and faults["corrupt"][r[8:]] > 0:
            faults["corrupt"][r[8:]] -= 1; save(); data = data[:-1] + b"?"
        (dst / r.rsplit("/", 1)[1] if dst.is_dir() else dst).write_bytes(data)
else:
    sys.exit(f"unexpected command: {a}")   # anything that could change the phone fails the test

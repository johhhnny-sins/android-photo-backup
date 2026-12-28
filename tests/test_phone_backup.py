"""Runs the whole program against a pretend phone. py -B tests\\test_phone_backup.py"""
import io, json, os, sys, tempfile, unittest
from contextlib import redirect_stdout
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import phone_backup as b
b.WAIT = 0


class T(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.phone, self.dest = Path(self.t.name, "phone"), Path(self.t.name, "Backup ă")
        os.environ["FAKE_PHONE"] = str(self.phone)
        os.environ["PHONE_BACKUP_ADB"] = json.dumps([sys.executable, "-B", str(Path(__file__).with_name("fake_adb.py"))])
        for n, d in {"DCIM/Camera/a.jpg": b"aaa", "DCIM/Camera/b 'x' & $y.jpg": b"bbbb", "DCIM/Camera/nuntă 写真.mp4": b"c" * 5000,
                     "Pictures/a.jpg": b"other a", "Download/09%3A30.pdf": b"pdf", "Notes/x.txt": b"note"}.items():
            p = self.phone / n; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(d); os.utime(p, (1.7e9, 1.7e9))

    def tearDown(self):
        self.t.cleanup()

    def faults(self, **k):
        Path(str(self.phone) + ".faults").write_text(json.dumps(k))

    def go(self, *a):
        out = io.StringIO(); out.reconfigure = lambda **k: None
        with redirect_stdout(out):
            code = b.main(list(a))
        return code, out.getvalue()

    def copy(self, *a):
        return self.go("copy", "--to", str(self.dest), *a)

    def test_copy_verify_and_continue(self):
        self.assertEqual(self.copy("--dry-run")[0], 0)
        self.assertFalse(self.dest.exists())
        code, out = self.copy()
        self.assertEqual(code, 0, out)
        self.assertEqual((self.dest / "DCIM/Camera/nuntă 写真.mp4").read_bytes(), b"c" * 5000)
        self.assertEqual((self.dest / "Download/09_30.pdf").read_bytes(), b"pdf")
        self.assertEqual(int((self.dest / "DCIM/Camera/a.jpg").stat().st_mtime), 1700000000)
        self.assertFalse((self.dest / "Notes").exists())
        self.assertFalse((self.dest / "_incoming").exists())
        self.assertIn("To copy: 0", self.copy()[1])
        self.assertIn("Notes", self.go("list", "--all")[1])
        self.assertEqual(self.go("verify", "--to", str(self.dest))[0], 0)
        (self.dest / "Pictures/a.jpg").write_bytes(b"OTHER A")
        (self.dest / "DCIM/Camera/a.jpg").unlink()
        self.assertEqual(self.go("verify", "--to", str(self.dest))[0], 1)
        self.assertIn("(2 now)", self.copy()[1])   # verify marked both, so copy brings them again
        self.assertEqual((self.dest / "Pictures/a.jpg").read_bytes(), b"OTHER A")
        self.assertEqual({p.read_bytes() for p in (self.dest / "Pictures").iterdir()}, {b"OTHER A", b"other a"})
        self.assertEqual(self.go("verify", "--to", str(self.dest))[0], 0)

    def test_cable_and_corruption(self):
        self.faults(cable=True, corrupt={"DCIM/Camera/a.jpg": 2})
        code, out = self.copy()
        self.assertEqual(code, 0, out)
        self.assertIn("Phone disconnected", out)
        self.assertEqual((self.dest / "DCIM/Camera/a.jpg").read_bytes(), b"aaa")

    def test_permanent_corruption_is_red(self):
        self.faults(corrupt={"DCIM/Camera/a.jpg": 99})
        code, out = self.copy()
        self.assertEqual(code, 1)
        self.assertIn("NOT COPIED: DCIM/Camera/a.jpg", out)
        self.assertFalse((self.dest / "DCIM/Camera/a.jpg").exists())

    def test_never_overwrites(self):
        (self.dest / "Pictures").mkdir(parents=True)
        (self.dest / "Pictures/a.jpg").write_bytes(b"mine")
        self.assertEqual(self.copy()[0], 0)
        (self.phone / "DCIM/Camera/a.jpg").write_bytes(b"edited on phone")
        self.assertEqual(self.copy()[0], 0)
        self.assertEqual((self.dest / "Pictures/a.jpg").read_bytes(), b"mine")
        self.assertEqual({p.read_bytes() for p in (self.dest / "Pictures").iterdir()}, {b"mine", b"other a"})
        self.assertEqual({p.read_bytes() for p in (self.dest / "DCIM/Camera").glob("a*")}, {b"aaa", b"edited on phone"})
        (self.phone / "DCIM/Camera/a.jpg").unlink()               # deleted on the phone: the copy stays
        self.assertEqual(self.copy()[0], 0)
        self.assertTrue((self.dest / "DCIM/Camera/a.jpg").exists())

    def test_damaged_state_line(self):
        self.copy()
        s = self.dest / "_phone_backup.tsv"
        s.write_bytes(s.read_bytes()[:-9])
        self.assertEqual(self.copy()[0], 0)
        self.assertEqual(len(list((self.dest / "DCIM/Camera").iterdir())), 3)

    def test_locked_phone(self):
        self.faults(state="unauthorized")
        with self.assertRaises(SystemExit) as e:
            self.copy()
        self.assertIn("unauthorized", str(e.exception))


if __name__ == "__main__":
    unittest.main()

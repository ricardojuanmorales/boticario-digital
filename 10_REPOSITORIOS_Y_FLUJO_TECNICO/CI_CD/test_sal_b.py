"""Isolated SAL-B tests; no network and no real user files."""
import argparse
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import sal_b as s

class SALB(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "root"
        self.root.mkdir()
        self.repo = self.root / "repositorio"
        self.remote = Path(self.tmp.name) / "remote.git"
        self.git(self.root, "init", "--bare", str(self.remote))
        self.git(self.root, "clone", str(self.remote), str(self.repo))
        self.git(self.repo, "config", "user.email", "salb@example.invalid")
        self.git(self.repo, "config", "user.name", "SALB test")
        self.git(self.repo, "switch", "-c", s.BRANCH)
        (self.repo / "README.md").write_text("initial")
        self.git(self.repo, "add", "README.md")
        self.git(self.repo, "commit", "-m", "initial")
        self.git(self.repo, "push", "-u", "origin", s.BRANCH)
        self.p = patch.object(s, "REMOTE", str(self.remote))
        self.p.start()
        self.addCleanup(self.p.stop)
        self.rel = "biblioteca/especies/test/v1/original/a.pdf"
        self.pkg = Path(self.tmp.name) / "package.zip"

    def git(self, p, *a):
        return subprocess.check_output(["git", "-C", str(p), *a], text=True, stderr=subprocess.STDOUT).strip()

    def package(self, rel=None, pid="BD101-0001", extra=None):
        rel = rel or self.rel
        data = b"sample"
        m = {"id": pid, "version_protocolo": "0.1", "tipo": "incremental-aditivo",
             "archivos": [{"ruta": rel, "bytes": len(data), "sha256": s.sha(data)}]}
        with zipfile.ZipFile(self.pkg, "w") as z:
            z.writestr("actualizacion.json", json.dumps(m))
            z.writestr("payload/" + rel, data)
            z.writestr("__main__.py", "raise RuntimeError('never execute')")
            if extra:
                z.writestr(extra, b"bad")
        return argparse.Namespace(root=str(self.root), paquete=str(self.pkg),
            sha256=s.sha(self.pkg.read_bytes()), solo_custodia=False, dry_run=False)

    def test_install_repeat_and_dry(self):
        a = self.package()
        a.dry_run = True
        s.run(a)
        self.assertFalse((self.root / "biblioteca").exists())
        self.assertFalse((self.root / ".sincronizacion").exists())
        a.dry_run = False
        s.run(a)
        s.run(a)
        self.assertEqual((self.root / self.rel).read_bytes(), b"sample")
        self.assertTrue((self.root / ".sincronizacion/recibos/sal-b-BD101-0001.json").is_file())

    def test_hash_and_extra(self):
        a = self.package()
        a.sha256 = "0" * 64
        with self.assertRaises(ValueError): s.run(a)
        a = self.package(extra="payload/extra")
        with self.assertRaises(ValueError): s.run(a)
        self.assertFalse((self.root / "biblioteca").exists())

    def test_traversal(self):
        a = self.package("biblioteca/especies/test/v1/../../evil")
        with self.assertRaises(ValueError): s.run(a)

    def test_conflict(self):
        a = self.package()
        dest = self.root / self.rel
        dest.parent.mkdir(parents=True)
        dest.write_bytes(b"original")
        with self.assertRaises(ValueError): s.run(a)
        self.assertEqual(dest.read_bytes(), b"original")

    def test_symlink(self):
        a = self.package()
        (self.root / "biblioteca").symlink_to(self.repo, target_is_directory=True)
        with self.assertRaises(ValueError): s.run(a)

    def test_dirty_and_ahead(self):
        a = self.package()
        (self.repo / "README.md").write_text("dirty")
        with self.assertRaises(ValueError): s.run(a)
        self.git(self.repo, "add", "README.md")
        self.git(self.repo, "commit", "-m", "local only")
        with self.assertRaises(ValueError): s.run(a)
        self.assertFalse((self.root / "biblioteca").exists())

    def test_fast_forward(self):
        a = self.package()
        other = Path(self.tmp.name) / "other"
        self.git(self.root, "clone", "-b", s.BRANCH, str(self.remote), str(other))
        self.git(other, "config", "user.email", "salb@example.invalid")
        self.git(other, "config", "user.name", "SALB test")
        (other / "README.md").write_text("remote advance")
        self.git(other, "add", "README.md")
        self.git(other, "commit", "-m", "remote")
        self.git(other, "push")
        s.run(a)
        self.assertEqual(self.git(self.repo, "rev-parse", "HEAD"), self.git(other, "rev-parse", "HEAD"))

    def test_order_and_legacy(self):
        a = self.package(pid="BD101-0002")
        with self.assertRaises((ValueError, FileNotFoundError)): s.run(a)
        receipt = self.root / ".sincronizacion/recibos/BD101-0001.json"
        receipt.parent.mkdir(parents=True, exist_ok=True)
        receipt.write_text(json.dumps({"paquete": "BD101-0001", "estado": "aplicado"}))
        s.run(a)

if __name__ == "__main__":
    unittest.main()

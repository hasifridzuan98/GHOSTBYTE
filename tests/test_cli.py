import subprocess
import sys
import unittest
import tempfile
from pathlib import Path

class CliTests(unittest.TestCase):
    def run_cli(self,*args):
        return subprocess.run([sys.executable,"-m","ghostbyte",*args],capture_output=True,text=True,timeout=10)
    def test_modules(self):
        self.assertIn("ghostcrypt",self.run_cli("modules").stdout)
    def test_storage(self):
        with tempfile.TemporaryDirectory() as d:
            db=str(Path(d)/"reports.db")
            self.assertEqual(self.run_cli("ghostcrypt","hello","--save",db).returncode,0)
            self.assertIn("sha256",self.run_cli("history",db).stdout)
    def test_password_argument_rejected(self):
        self.assertNotEqual(self.run_cli("ghostpass","example").returncode,0)

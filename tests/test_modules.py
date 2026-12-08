import unittest, tempfile
from pathlib import Path
from ghostbyte.modules import *
class Tests(unittest.TestCase):
    def test_hash(self): self.assertEqual(crypt('hello')['sha256'],hashlib.sha256(b'hello').hexdigest())
    def test_password(self): self.assertTrue(password('abc')['short'])
    def test_phish(self): self.assertIn('not HTTPS',phish('http://example.org')['flags'])
    def test_recon(self): self.assertTrue(recon('127.0.0.1')['loopback'])
    def test_scan_invalid(self):
        with self.assertRaises(ValueError): scan('0')
    def test_files(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'x'; p.write_text('127.0.0.1\n'); self.assertEqual(net(p)['address_counts'],{'127.0.0.1':1}); self.assertEqual(trace(p)['size'],10); self.assertIn('content-security-policy',web(p)['missing_headers']); p.write_text('{}'); self.assertEqual(report(p)['findings'],{})
    def test_local(self): self.assertIn('os',audit('')); self.assertIn('free_bytes',guard('.')); self.assertEqual(intel('127.0.0.1')['type'],'ip')

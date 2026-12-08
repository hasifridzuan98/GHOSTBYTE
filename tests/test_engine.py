import unittest
import tempfile
from pathlib import Path
from ghostbyte.engine import Engine
from ghostbyte.storage import ReportStore

class EngineTests(unittest.TestCase):
    def test_dispatch(self):
        self.assertEqual(len(Engine().names()),12)
        self.assertIn("sha256",Engine().execute("ghostcrypt","hello"))
    def test_unknown(self):
        with self.assertRaises(ValueError):
            Engine().execute("unknown","")
    def test_storage(self):
        with tempfile.TemporaryDirectory() as d:
            store=ReportStore(Path(d)/"reports.db")
            store.save("ghostcrypt",{"test":True})
            self.assertEqual(store.list()[0]["result"],{"test":True})
            with self.assertRaises(ValueError):
                store.save("ghostpass",{})

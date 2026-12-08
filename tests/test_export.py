import unittest
from ghostbyte.export import render_html
from ghostbyte.api import ALLOWED
class ExportTests(unittest.TestCase):
    def test_escape(self):
        self.assertNotIn("<script>",render_html([{"x":"<script>"}]))
    def test_api_scope(self):
        self.assertFalse({"ghostpass","ghosttrace","ghostscan","ghostreport","ghostnet","ghostweb","ghostguard"} & ALLOWED)

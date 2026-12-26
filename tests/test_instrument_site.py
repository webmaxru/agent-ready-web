"""The deploy-time analytics beacon (tools/instrument_site.py)."""
import contextlib
import io
import json
import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import instrument_site as ins  # noqa: E402

CSP_OK = ("default-src 'none'; script-src 'self' https://static.cloudflareinsights.com; "
          "connect-src 'self' https://cloudflareinsights.com")
CSP_OLD = "default-src 'none'; script-src 'self' 'sha256-abc'; connect-src 'self'"


class InstrumentSite(unittest.TestCase):
    def site(self, csp, pages=("index.html", "01-chapter.html")):
        d = pathlib.Path(tempfile.mkdtemp())
        (d / "staticwebapp.config.json").write_text(
            json.dumps({"globalHeaders": {"Content-Security-Policy": csp}}), encoding="utf-8")
        for name in pages:
            (d / name).write_text(f"<!doctype html><html><head><title>{name}</title></head>"
                                  f"<body>text</body></html>", encoding="utf-8")
        return d

    def test_every_page_gets_the_beacon_once_before_head_end(self):
        d = self.site(CSP_OK)
        self.assertEqual(ins.main([str(d)]), 0)
        for page in d.glob("*.html"):
            text = page.read_text(encoding="utf-8")
            self.assertEqual(text.count(ins.BEACON_TOKEN), 1, page.name)
            self.assertLess(text.index(ins.MARK), text.index("</head>"), page.name)
        self.assertEqual(ins.main([str(d)]), 0)  # idempotent
        self.assertEqual((d / "index.html").read_text(encoding="utf-8").count(ins.MARK), 1)

    def test_no_beacon_when_the_csp_would_block_it(self):
        d = self.site(CSP_OLD)
        before = (d / "index.html").read_text(encoding="utf-8")
        # the script warns with a GitHub annotation; keep it out of CI's annotation list
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(ins.main([str(d)]), 0)  # a deploy of an older release still goes through
        self.assertEqual((d / "index.html").read_text(encoding="utf-8"), before)
        self.assertFalse((d / "index.html").read_text(encoding="utf-8").count(ins.MARK))

    def test_check_mode_reports_missing_beacons(self):
        d = self.site(CSP_OK)
        self.assertEqual(ins.main([str(d), "--check"]), 1)
        ins.main([str(d)])
        self.assertEqual(ins.main([str(d), "--check"]), 0)

    def test_markdown_pages_and_other_files_are_left_alone(self):
        d = self.site(CSP_OK)
        (d / "01-chapter.md").write_text("# Chapter\n", encoding="utf-8")
        (d / "llms.txt").write_text("book\n", encoding="utf-8")
        ins.main([str(d)])
        self.assertEqual((d / "01-chapter.md").read_text(encoding="utf-8"), "# Chapter\n")
        self.assertEqual((d / "llms.txt").read_text(encoding="utf-8"), "book\n")


if __name__ == "__main__":
    unittest.main()

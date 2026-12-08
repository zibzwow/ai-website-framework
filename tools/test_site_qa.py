"""Small offline regression set using fictional temporary builds."""
import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from site_qa import Audit, compare, main

ORIGIN = "https://example.test"
ROUTES = ["/", "/topic/"]


def html(route, preview=False):
    title = "Example home" if route == "/" else "Example topic"
    link = "/topic/#details" if route == "/" else "/"
    robots = '<meta name="robots" content="noindex,nofollow">' if preview else ""
    return (
        '<!doctype html><html lang="en"><head><title>' + title + '</title>'
        '<meta name="description" content="Description of ' + title + '">'
        '<link rel="canonical" href="' + ORIGIN + route + '">' + robots +
        '<script type="application/ld+json">{"@type":"WebPage"}</script>'
        '</head><body><main><h1>' + title + '</h1><a href="' + link + '">Read</a>'
        '<h2 id="details">Details</h2><img src="/assets/picture.svg" alt="">'
        '</main></body></html>'
    )


def fixture(root, preview=False):
    (root / "topic").mkdir(parents=True)
    (root / "assets").mkdir()
    (root / "index.html").write_text(html("/", preview), encoding="utf-8")
    (root / "topic/index.html").write_text(html("/topic/", preview), encoding="utf-8")
    (root / "assets/picture.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"/>', encoding="utf-8")
    (root / "404.html").write_text('<html><meta name="robots" content="noindex"><h1>Not found</h1></html>', encoding="utf-8")
    robots = "User-agent: *\nDisallow: /\n" if preview else "User-agent: *\nDisallow:\nSitemap: " + ORIGIN + "/sitemap.xml\n"
    (root / "robots.txt").write_text(robots, encoding="utf-8")
    if not preview:
        (root / "sitemap.xml").write_text(
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
            "".join("<url><loc>" + ORIGIN + r + "</loc></url>" for r in ROUTES) +
            "</urlset>", encoding="utf-8")


class StaticQA(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.work = Path(self.temp.name)
        self.root = self.work / "release"
        fixture(self.root)
        self.routes = self.work / "routes.json"
        self.routes.write_text(json.dumps(ROUTES), encoding="utf-8")

    def audit(self, root=None, profile="release", excluded=()):
        return Audit(root or self.root, ORIGIN, profile, ROUTES, excluded, []).run()

    def codes(self, result=None):
        return {f["code"] for f in (result or self.audit())["findings"]}

    def change(self, file, old, new):
        p = self.root / file
        p.write_text(p.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")

    def test_clean_build_and_manifest(self):
        result = self.audit()
        self.assertEqual(result["static_result"], "PASS")
        self.assertEqual(result["findings"], [])
        self.assertEqual(result["manifest_sha256"], self.audit()["manifest_sha256"])
        self.assertEqual(result["actual_routes"], ROUTES)

    def test_metadata_and_schema(self):
        self.change("topic/index.html", "Example topic", "Example home")
        self.change("index.html", ORIGIN + '/"', ORIGIN + '/wrong/"')
        self.change("index.html", '{"@type":"WebPage"}', '{"broken":}')
        self.assertTrue({"DUPLICATE_TITLE", "DUPLICATE_H1", "DUPLICATE_DESCRIPTION",
                         "CANONICAL", "JSONLD_PARSE"} <= self.codes())

    def test_links_assets_and_fragments(self):
        self.change("index.html", "/topic/#details", "/topic/#absent")
        self.change("index.html", "/assets/picture.svg", "/assets/missing.svg")
        self.change("topic/index.html", 'href="/"', 'href="/index.html"')
        self.assertTrue({"BROKEN_FRAGMENT", "BROKEN_LOCAL_REF", "NON_CLEAN_LINK"} <= self.codes())

    def test_expected_route_inventory(self):
        (self.root / "topic/index.html").unlink()
        (self.root / "extra").mkdir()
        (self.root / "extra/index.html").write_text(html("/"), encoding="utf-8")
        self.assertTrue({"MISSING_ROUTE", "EXTRA_ROUTE"} <= self.codes())

    def test_preview_and_release(self):
        preview = self.work / "preview"
        fixture(preview, True)
        a, b = self.audit(), self.audit(preview, "preview")
        self.assertEqual(a["static_result"], "PASS")
        self.assertEqual(b["static_result"], "PASS")
        self.assertEqual({f["code"] for f in compare(a, b)}, {"PROFILE_BYTE_DIFF"})
        self.change("index.html", "<head>", '<head><meta name="robots" content="noindex">')
        self.assertIn("INDEX_POLICY", self.codes())

    def test_excluded_route(self):
        self.change("topic/index.html", "<head>", '<head><meta name="robots" content="none">')
        self.change("sitemap.xml", "<url><loc>" + ORIGIN + "/topic/</loc></url>", "")
        self.assertEqual(self.audit(excluded=["/topic/"])["static_result"], "PASS")

    def test_sitemap_and_robots(self):
        self.change("sitemap.xml", ORIGIN + "/topic/", ORIGIN + "/wrong/")
        self.change("robots.txt", "Disallow:\n", "Disallow: /\n")
        self.assertTrue({"SITEMAP_SET", "ROBOTS_ROOT_BLOCK"} <= self.codes())

    def test_public_boundary(self):
        (self.root / "BRIEF.md").write_text("private", encoding="utf-8")
        (self.root / ".env").write_text("synthetic", encoding="utf-8")
        (self.root / "unknown.zip").write_bytes(b"fixture")
        (self.root / "assets/example.txt").write_text("-----BEGIN PRIVATE KEY-----", encoding="utf-8")
        self.assertTrue({"PRIVATE_PATH", "UNEXPECTED_FILE", "SECRET_PATTERN"} <= self.codes())

    def test_cli_and_safe_report(self):
        args = ["--root", str(self.root), "--origin", ORIGIN, "--routes", str(self.routes)]
        report = self.work / "report.json"
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(args + ["--report", str(report)]), 0)
            self.assertEqual(main(args + ["--report", str(report)]), 2)
            self.assertEqual(main(args + ["--report", str(self.root / "report.json")]), 2)
            self.change("index.html", "/topic/#details", "/missing/")
            self.assertEqual(main(args), 1)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertFalse(data["release_approved"])
        self.assertTrue(data["not_verified"])

    def test_xml_dtd_rejected(self):
        (self.root / "sitemap.xml").write_text(
            '<!DOCTYPE urlset [<!ENTITY x "test">]><urlset>&x;</urlset>',
            encoding="utf-8")
        self.assertIn("SITEMAP_PARSE", self.codes())

    def test_external_reference_not_fetched(self):
        self.change("index.html", "/topic/#details", "https://external.test/page")
        result = self.audit()
        self.assertEqual(result["external_references_not_checked"], 1)
        self.assertIn("ORPHAN_ROUTE", self.codes(result))


if __name__ == "__main__":
    unittest.main()

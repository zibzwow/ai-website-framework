#!/usr/bin/env python3
"""Read-only, offline AWDF static build audit. Python 3.10+; no dependencies."""
import argparse
import hashlib
import json
import os
import posixpath
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

VERSION = "0.1.0"
PRIVATE_NAMES = {
    ".git", ".env", ".svn", ".hg", ".idea", ".vscode", "__pycache__",
    "node_modules", "knowledge", "originals", "qa", "tools", "src",
    "brief.md", "blueprint.md", "decisions.md", "project-state.md",
    "readme.md", "release.md", "qa.md", "editorial-qa.md", "seo-qa.md",
    "design-qa.md", "image-plan.md", "art-direction.md", "seo-map.md",
}
PUBLIC_SUFFIXES = {
    ".html", ".htm", ".css", ".js", ".mjs", ".svg", ".png", ".jpg",
    ".jpeg", ".gif", ".webp", ".avif", ".ico", ".woff", ".woff2",
    ".ttf", ".otf", ".txt", ".xml", ".json", ".webmanifest", ".pdf",
    ".mp4", ".webm", ".mp3", ".ogg", ".wav",
}
UNVERIFIED = [
    "Approved Blueprint and semantic intent, evidence/claims, localization quality and rights",
    "Rendered layout, responsive asset selection, browser behavior, accessibility and performance",
    "Full HTML/CSS/JS validation, schema vocabulary/eligibility and hreflang semantics",
    "CSS url()/imports, JS-generated resources, data URLs, external URLs and srcset data URLs",
    "Complete secret detection, security/privacy audit and external integration authorization",
    "Effective HTTP status, redirects, TLS, headers, access controls, CDN and robots crawler behavior",
    "Production deployment, actual indexing, rankings and release approval",
]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def origin_value(value):
    p = urlsplit(value)
    if (p.scheme != "https" or not p.hostname or p.username or p.password
            or p.path not in ("", "/") or p.query or p.fragment):
        raise ValueError("origin must be an HTTPS origin without a path, query or credentials")
    return "https://" + p.netloc.lower()


def valid_route(route):
    return (route == "/" or bool(re.fullmatch(r"/(?:[A-Za-z0-9._~-]+/)+", route))) and not any(
        p in (".", "..") for p in route.split("/")
    )


def clean_route(rel):
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[:-len("index.html")]
    return None


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.lang = []
        self.titles = []
        self.h1 = []
        self.descriptions = []
        self.canonicals = []
        self.robots = []
        self.jsonld = []
        self.ids = []
        self.refs = []
        self.missing_alt = 0
        self.skipped_srcsets = 0
        self.capture = None
        self.chunks = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.append(a["name"])
        if tag == "html":
            self.lang.append(a.get("lang") or "")
        if tag in ("title", "h1"):
            self.capture, self.chunks = tag, []
        if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
            self.capture, self.chunks = "jsonld", []
        if tag == "meta":
            name = (a.get("name") or "").lower()
            content = a.get("content") or ""
            if name == "description":
                self.descriptions.append(content)
            if name in ("robots", "googlebot"):
                self.robots.append((name, content.lower()))
        if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonicals.append(a.get("href") or "")
        if tag == "img" and a.get("alt") is None:
            self.missing_alt += 1
        for attr in {
            "a": ("href",), "img": ("src",), "source": ("src",),
            "script": ("src",), "video": ("src", "poster"), "audio": ("src",),
            "iframe": ("src",), "track": ("src",), "link": ("href",),
        }.get(tag, ()):
            if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
                continue
            if a.get(attr):
                self.refs.append((tag, attr, a[attr]))
        if tag in ("img", "source") and a.get("srcset"):
            value = a["srcset"]
            if "data:" in value.lower():
                self.skipped_srcsets += 1
            else:
                for part in value.split(","):
                    fields = part.strip().split()
                    if fields:
                        self.refs.append((tag, "srcset", fields[0]))
        if tag == "base":
            self.refs.append(("base", "href", a.get("href") or ""))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_data(self, data):
        if self.capture:
            self.chunks.append(data)

    def handle_endtag(self, tag):
        if self.capture and (tag == self.capture or (tag == "script" and self.capture == "jsonld")):
            value = "".join(self.chunks)
            if self.capture == "jsonld":
                self.jsonld.append(value)
            else:
                (self.titles if tag == "title" else self.h1).append(" ".join(value.split()))
            self.capture, self.chunks = None, []

    def noindex(self):
        # Conservative meta-only policy. X-Robots-Tag is not available offline.
        return any(re.search(r"(?:^|[\s,])(?:noindex|none)(?:$|[\s,])", v) for _, v in self.robots)


class Audit:
    def __init__(self, root, origin, profile, routes, excluded, allow_files):
        self.root = root
        self.origin = origin
        self.profile = profile
        self.routes = set(routes)
        self.excluded = set(excluded)
        self.allow_files = set(allow_files)
        self.findings = []
        self.inventory = {}
        self.pages = {}
        self.paths = {}
        self.external_refs = 0
        self.skipped_refs = 0

    def add(self, code, location, message, severity="error"):
        # Never include secret values or arbitrary URL queries in report findings.
        self.findings.append({"severity": severity, "code": code,
                              "location": location, "message": message})

    def scan(self):
        if not self.root.is_dir() or self.root.is_symlink():
            raise ValueError("audit root must be an existing real directory")
        def onerror(error):
            raise error

        for directory, dirs, names in os.walk(self.root, followlinks=False, onerror=onerror):
            folder = Path(directory)
            for name in sorted(dirs + names):
                path = folder / name
                rel = path.relative_to(self.root).as_posix()
                lower = name.lower()
                if path.is_symlink():
                    self.add("SYMLINK", rel, "Symlink not followed; public boundary is unsafe")
                    if name in dirs:
                        dirs.remove(name)
                    continue
                if lower in PRIVATE_NAMES or lower.startswith(".env.") or (
                        name.startswith(".") and lower not in (".htaccess", ".well-known")):
                    self.add("PRIVATE_PATH", rel, "Private or unexpected hidden path in public root")
                    if name in dirs:
                        dirs.remove(name)
                    continue
                if name in dirs:
                    continue
                if not path.is_file():
                    self.add("SPECIAL_FILE", rel, "Not a regular public file")
                    continue
                data = path.read_bytes()
                self.inventory[rel] = {"size": len(data), "sha256": sha(data)}
                if rel not in self.allow_files and name != ".htaccess" and path.suffix.lower() not in PUBLIC_SUFFIXES:
                    self.add("UNEXPECTED_FILE", rel, "File type outside default public allowlist")
                if path.suffix.lower() in (".pem", ".key", ".p12", ".pfx"):
                    self.add("KEY_FILE", rel, "Potential private key material")
                if path.suffix.lower() in (".html", ".htm", ".css", ".js", ".mjs", ".json", ".txt", ".xml", ".svg"):
                    if re.search(rb"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}", data):
                        self.add("SECRET_PATTERN", rel, "Potential credential pattern; inspect securely")
                if path.suffix.lower() in (".html", ".htm"):
                    page = Page()
                    try:
                        page.feed(data.decode("utf-8-sig"))
                        page.close()
                    except (UnicodeError, ValueError):
                        self.add("HTML_READ", rel, "HTML is not readable UTF-8 or parser failed")
                        continue
                    self.paths[rel] = page
                    route = clean_route(rel)
                    if route:
                        self.pages[route] = page
                    elif rel != "404.html":
                        self.add("NON_CLEAN_HTML", rel, "HTML outside directory-index convention; inspect route policy")

    def page_checks(self):
        actual = set(self.pages)
        for route in sorted(self.routes - actual):
            self.add("MISSING_ROUTE", route, "Approved route missing from build")
        for route in sorted(actual - self.routes):
            self.add("EXTRA_ROUTE", route, "Built route absent from approved inventory")
        if "404.html" not in self.paths:
            self.add("MISSING_404", "404.html", "Missing error document (HTTP behavior not tested)")
        elif not self.paths["404.html"].noindex():
            self.add("ERROR_INDEX_POLICY", "404.html", "AWDF error document should carry noindex", "warning")
        if "/" not in actual:
            self.add("MISSING_HOME", "/", "Root index.html absent")
        unique = {"TITLE": {}, "DESCRIPTION": {}, "H1": {}}
        for route, page in sorted(self.pages.items()):
            for name, values in (("TITLE", page.titles), ("DESCRIPTION", page.descriptions), ("H1", page.h1)):
                if len(values) != 1 or not values[0].strip():
                    self.add(name + "_COUNT", route, "Expected exactly one nonempty " + name.lower())
                else:
                    value = " ".join(values[0].lower().split())
                    if value in unique[name]:
                        self.add("DUPLICATE_" + name, route, "Same value as " + unique[name][value])
                    else:
                        unique[name][value] = route
            if len(page.lang) != 1 or not re.fullmatch(r"[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*", page.lang[0]):
                self.add("LANG", route, "Missing or malformed HTML lang; semantic locale not verified")
            expected = self.origin + route
            if page.canonicals != [expected]:
                self.add("CANONICAL", route, "Expected exactly one self-canonical: " + expected)
            expected_noindex = self.profile == "preview" or route in self.excluded
            if page.noindex() != expected_noindex:
                self.add("INDEX_POLICY", route, "Meta noindex state disagrees with supplied profile/route policy")
            if page.missing_alt:
                self.add("MISSING_ALT", route, "Image elements missing alt: " + str(page.missing_alt))
            if page.skipped_srcsets:
                self.add("SRCSET_UNCHECKED", route, "Data-URL srcset requires browser review", "warning")
            if len(page.ids) != len(set(page.ids)):
                self.add("DUPLICATE_ID", route, "Duplicate id/name anchor values", "warning")
            for number, block in enumerate(page.jsonld, 1):
                try:
                    parsed = json.loads(block, parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)))
                    if not isinstance(parsed, (dict, list)):
                        raise ValueError("not object/array")
                except (ValueError, RecursionError):
                    self.add("JSONLD_PARSE", route, "JSON-LD block " + str(number) + " is not valid JSON object/array")
        if not any(p.jsonld for p in self.pages.values()):
            self.add("JSONLD_ABSENT", "/", "No JSON-LD detected; check applicability manually", "warning")

    def link_checks(self):
        incoming = {r: set() for r in self.pages}
        for rel, page in sorted(self.paths.items()):
            source = clean_route(rel) or "/" + rel
            if any(tag == "base" for tag, _, _ in page.refs):
                self.add("BASE_UNSUPPORTED", source, "HTML base changes URL resolution; verify manually")
                continue
            for tag, attr, value in page.refs:
                value = value.strip()
                try:
                    original = urlsplit(value)
                    if original.scheme and original.scheme not in ("https", "http"):
                        if original.scheme == "javascript":
                            self.add("JS_URL", source, "javascript: URL requires removal")
                        else:
                            self.skipped_refs += 1
                        continue
                    target = urlsplit(urljoin(self.origin + source, value))
                    if target.netloc.lower() != urlsplit(self.origin).netloc:
                        self.external_refs += 1
                        continue
                    if target.scheme != "https":
                        self.add("INTERNAL_HTTP", source, "Same-host reference uses noncanonical HTTP")
                    decoded = unquote(target.path or "/")
                    if ("\\" in decoded or "\x00" in decoded or
                            any(x in (".", "..") for x in decoded.split("/"))):
                        self.add("UNSAFE_URL_PATH", source, "Ambiguous or unsafe local URL path")
                        continue
                    normalized = posixpath.normpath(decoded).lstrip("/")
                    if decoded.endswith("/") or decoded == "/":
                        dest = (normalized + "/" if normalized and normalized != "." else "") + "index.html"
                    else:
                        dest = normalized
                    if dest not in self.inventory:
                        if not decoded.endswith("/") and decoded + "/" in self.pages:
                            self.add("NON_CLEAN_LINK", source, "Link to noncanonical slash variant: " + decoded)
                        else:
                            self.add("BROKEN_LOCAL_REF", source, "Missing local " + attr + " target: " + decoded)
                        continue
                    route = clean_route(dest)
                    if tag == "a" and route:
                        if decoded != route:
                            self.add("NON_CLEAN_LINK", source, "Link uses noncanonical path: " + decoded)
                        if route != source:
                            incoming[route].add(source)
                    if target.fragment and dest in self.paths:
                        if unquote(target.fragment) not in self.paths[dest].ids:
                            self.add("BROKEN_FRAGMENT", source, "Missing fragment on " + decoded)
                except (ValueError, UnicodeError):
                    self.add("INVALID_URL", source, "Malformed reference; inspect source")
        for route, sources in sorted(incoming.items()):
            if route != "/" and route not in self.excluded and not sources:
                self.add("ORPHAN_ROUTE", route, "No incoming crawlable internal anchor detected")

    def sitemap_robots(self):
        expected = {self.origin + r for r in self.routes - self.excluded}
        if self.profile == "preview":
            expected = set()
        sitemap = self.root / "sitemap.xml"
        if "sitemap.xml" not in self.inventory:
            if expected:
                self.add("MISSING_SITEMAP", "sitemap.xml", "Missing release sitemap")
        else:
            try:
                # Reject DTD/entity declarations before standard-library XML parsing.
                data = sitemap.read_text(encoding="utf-8-sig")
                if re.search(r"<!\s*(?:DOCTYPE|ENTITY)", data, re.I):
                    raise ValueError("DTD not allowed")
                tree = ET.fromstring(data)
                ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
                if tree.tag != ns + "urlset":
                    raise ValueError("expected sitemap urlset")
                urls = []
                for item in tree.findall(ns + "url"):
                    locs = item.findall(ns + "loc")
                    if len(locs) != 1 or not (locs[0].text or "").strip():
                        raise ValueError("expected one nonempty loc")
                    urls.append(locs[0].text.strip())
                if self.profile == "preview" and urls:
                    self.add("PREVIEW_SITEMAP", "sitemap.xml", "Preview exposes sitemap URLs", "warning")
                elif self.profile == "release" and (set(urls) != expected or len(urls) != len(set(urls))):
                    self.add("SITEMAP_SET", "sitemap.xml", "URLs differ from intended indexable route set or contain duplicates")
            except (ET.ParseError, ValueError, UnicodeError):
                self.add("SITEMAP_PARSE", "sitemap.xml", "Invalid/unsupported sitemap; expected a simple XML urlset")
        if "robots.txt" not in self.inventory:
            self.add("MISSING_ROBOTS", "robots.txt", "Missing explicit robots policy")
            return
        try:
            content = (self.root / "robots.txt").read_text(encoding="utf-8-sig")
        except UnicodeError:
            self.add("ROBOTS_READ", "robots.txt", "robots.txt is not UTF-8")
            return
        directives = []
        agents = []
        had_rules = False
        for line in content.splitlines():
            line = line.split("#", 1)[0].strip()
            if ":" not in line:
                continue
            key, value = (x.strip() for x in line.split(":", 1))
            key = key.lower()
            if key == "user-agent":
                if had_rules:
                    agents, had_rules = [], False
                agents.append(value.lower())
            elif key in ("allow", "disallow"):
                had_rules = True
                directives.append((tuple(agents), key, value))
        if self.profile == "release" and expected:
            for agents, key, value in directives:
                if ("*" in agents or "googlebot" in agents) and key == "disallow" and value == "/":
                    self.add("ROBOTS_ROOT_BLOCK", "robots.txt", "Blanket disallow for relevant crawler; inspect exceptions")
            sitemap_lines = [l.split(":", 1)[1].strip() for l in content.splitlines()
                             if ":" in l and l.split(":", 1)[0].strip().lower() == "sitemap"]
            if self.origin + "/sitemap.xml" not in sitemap_lines:
                self.add("ROBOTS_SITEMAP", "robots.txt", "Canonical sitemap directive not found", "warning")

    def run(self):
        self.scan()
        self.page_checks()
        self.link_checks()
        self.sitemap_robots()
        return {
            "profile": self.profile, "root": str(self.root),
            "origin": self.origin, "expected_routes": sorted(self.routes),
            "excluded_routes": sorted(self.excluded),
            "actual_routes": sorted(self.pages), "html_files": len(self.paths),
            "manifest": dict(sorted(self.inventory.items())),
            "manifest_sha256": sha(json.dumps(self.inventory, sort_keys=True, separators=(",", ":")).encode()),
            "external_references_not_checked": self.external_refs,
            "other_reference_schemes_not_checked": self.skipped_refs,
            "findings": self.findings,
            "static_result": "FAIL" if any(f["severity"] == "error" for f in self.findings) else "PASS",
        }


def compare(a, b):
    findings = []
    left, right = a["manifest"], b["manifest"]
    for path in sorted(set(left) | set(right)):
        if path in ("robots.txt", "sitemap.xml", ".htaccess"):
            continue
        if path not in left or path not in right:
            findings.append({"severity": "warning", "code": "PROFILE_FILE_SET",
                             "location": path, "message": "File exists in only one profile; review intended difference"})
        elif left[path]["sha256"] != right[path]["sha256"]:
            findings.append({"severity": "warning", "code": "PROFILE_BYTE_DIFF",
                             "location": path, "message": "Bytes differ; verify content/asset equivalence or intended profile change"})
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="Existing isolated public build root")
    parser.add_argument("--origin", required=True, help="Approved canonical HTTPS origin")
    parser.add_argument("--routes", required=True, type=Path, help="JSON array of approved directory-style routes")
    parser.add_argument("--profile", choices=("preview", "release"), default="release")
    parser.add_argument("--exclude", action="append", default=[], help="Intended noindex release route; repeat")
    parser.add_argument("--preview", type=Path, help="Separate preview root to audit with release")
    parser.add_argument("--allow-file", action="append", default=[], help="Explicit exceptional relative public file path")
    parser.add_argument("--report", type=Path, help="Write JSON to new file OUTSIDE audited roots; otherwise stdout")
    args = parser.parse_args(argv)
    try:
        origin = origin_value(args.origin)
        routes = json.loads(args.routes.read_text(encoding="utf-8"))
        if (not isinstance(routes, list) or not all(isinstance(r, str) and valid_route(r) for r in routes)
                or len(routes) != len(set(routes)) or "/" not in routes):
            raise ValueError("routes must be unique clean ASCII directory-style routes including /")
        if not set(args.exclude) <= set(routes):
            raise ValueError("excluded routes must be in approved route inventory")
        if args.root.is_symlink() or (args.preview and args.preview.is_symlink()):
            raise ValueError("audit roots must not be symlinks")
        root = args.root.resolve()
        preview = args.preview.resolve() if args.preview else None
        if preview and (args.profile != "release" or preview == root or
                        root in preview.parents or preview in root.parents):
            raise ValueError("preview comparison needs distinct non-nested release/preview roots")
        if args.report:
            destination = args.report.resolve()
            if any(destination == r or r in destination.parents for r in (root, preview) if r):
                raise ValueError("report must be outside audited public roots")
            if args.report.exists() or args.report.is_symlink():
                raise ValueError("report must be a new file")
        release = Audit(root, origin, args.profile, routes, args.exclude, args.allow_file).run()
        results = [release]
        differences = []
        if preview:
            other = Audit(preview, origin, "preview", routes, args.exclude, args.allow_file).run()
            results.append(other)
            differences = compare(release, other)
        failed = any(r["static_result"] == "FAIL" for r in results)
        report = {"tool": "AWDF static QA", "version": VERSION,
                  "static_result": "FAIL" if failed else "PASS",
                  "audits": results, "profile_comparison": differences,
                  "not_verified": UNVERIFIED, "release_approved": False}
        output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.report:
            with args.report.open("x", encoding="utf-8") as handle:
                handle.write(output)
            print("Static " + report["static_result"] + "; report: " + str(args.report))
        else:
            print(output, end="")
        return 1 if failed else 0
    except (OSError, ValueError, RecursionError) as exc:
        print("Audit could not complete: " + type(exc).__name__ + ": " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())

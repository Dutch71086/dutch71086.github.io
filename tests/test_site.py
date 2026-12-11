import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = "https://dutch71086.github.io"

class Document(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True)
        self.elements = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {p.relative_to(ROOT).as_posix(): p.read_text()
                     for p in ROOT.rglob("*.html") if ".git" not in p.parts}
        cls.docs = {name: Document(text) for name, text in cls.pages.items()}

    def test_expected_pages_and_terms(self):
        for path in ["index.html", "terms.html", "about.html", "contact.html",
                     "privacy-policy.html", "blog/how-i-made-first-500.html"]:
            self.assertIn(path, self.pages)

    def test_local_links_assets_and_fragments_resolve(self):
        for name, doc in self.docs.items():
            for tag, attrs in doc.elements:
                value = attrs.get("href") or attrs.get("src")
                if not value or urlsplit(value).scheme or value.startswith("//"):
                    continue
                link = urlsplit(value)
                target = (ROOT / name).parent / unquote(link.path) if link.path else ROOT / name
                target = target.resolve()
                self.assertTrue(target.is_relative_to(ROOT), (name, value))
                self.assertTrue(target.is_file(), (name, value))
                if link.fragment and target.suffix == ".html":
                    ids = {a.get("id") for _, a in Document(target.read_text()).elements}
                    self.assertIn(link.fragment, ids, (name, value))

    def test_metadata_and_accessible_navigation(self):
        for name, doc in self.docs.items():
            with self.subTest(page=name):
                self.assertEqual(sum(tag == "h1" for tag, _ in doc.elements), 1)
                self.assertTrue(any(t == "html" and a.get("lang") == "en" for t, a in doc.elements))
                for key in ["description", "viewport", "google-adsense-account"]:
                    self.assertTrue(any(t == "meta" and a.get("name") == key and a.get("content")
                                        for t, a in doc.elements), (name, key))
                canonical = [a["href"] for t, a in doc.elements if t == "link" and a.get("rel") == "canonical"]
                expected = "/" if name == "index.html" else "/" + name
                if name == "how-i-made-first-500.html":
                    expected = "/blog/how-i-made-first-500.html"
                self.assertEqual(canonical, [DOMAIN + expected])
                navs = [a for t, a in doc.elements if t == "nav" and a.get("aria-label")]
                self.assertEqual(len(navs), 2)
                self.assertIn('href="#main"', self.pages[name])
                self.assertNotIn("onclick=", self.pages[name])

    def test_no_fake_forms_checkout_or_ad_placeholders(self):
        for name, text in self.pages.items():
            with self.subTest(page=name):
                self.assertNotIn("<form", text)
                for bad in ["YOUR_PAYPAL", "YOUR_CHECKOUT", "stripeUrl",
                            "SPOT ", "data-ad-slot", "window.adsbygoogle",
                            "adblock-msg", "anchor-ad", "Message sent!",
                            "has been added to the list", "Most creators earn"]:
                    self.assertNotIn(bad, text)

    def test_existing_loader_only_on_home_no_new_tracking(self):
        scripts = [(name, attrs.get("src", "")) for name, doc in self.docs.items()
                   for tag, attrs in doc.elements if tag == "script"]
        self.assertEqual(scripts, [("index.html", "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4936383832290016")])
        self.assertIn("Consent configuration is unverified", self.pages["privacy-policy.html"])
        self.assertIn("Google and other third-party vendors may use cookies", self.pages["privacy-policy.html"])

    def test_ads_txt_real_existing_id_and_sitemap(self):
        self.assertEqual((ROOT / "ads.txt").read_text().strip(),
                         "google.com, pub-4936383832290016, DIRECT, f08c47fec0942fa0")
        tree = ET.fromstring((ROOT / "sitemap.xml").read_text())
        urls = {loc.text for loc in tree.findall(".//{*}loc")}
        expected = {DOMAIN + ("/" if p == "index.html" else "/" + p)
                    for p in self.pages if p != "how-i-made-first-500.html"}
        self.assertEqual(urls, expected)
        self.assertIn(f"Sitemap: {DOMAIN}/sitemap.xml", (ROOT / "robots.txt").read_text())
        self.assertNotIn("Disallow: /", (ROOT / "robots.txt").read_text())

    def test_honest_contact_earnings_and_content(self):
        self.assertIn("issues/new", self.pages["contact.html"])
        self.assertIn("Private contact is not configured", self.pages["contact.html"])
        self.assertIn("hypothetical", self.pages["blog/how-i-made-first-500.html"])
        self.assertNotIn("Here's the honest breakdown", self.pages["blog/how-i-made-first-500.html"])
        self.assertIn("$463.50", self.pages["blog/how-i-made-first-500.html"])
        for name in self.pages:
            if name.startswith("products/"):
                text_only = re.sub("<[^>]+>", " ", self.pages[name])
                self.assertGreater(len(text_only.split()), 250)

    def test_static_performance_budget(self):
        # Structural budget, not a claim about field Core Web Vitals.
        for name, text in self.pages.items():
            self.assertLess(len(text.encode()), 18000, name)
            self.assertNotIn("fonts.googleapis.com", text)
            self.assertNotIn("<iframe", text)
        self.assertLess((ROOT / "assets/site.css").stat().st_size, 5000)

if __name__ == "__main__":
    unittest.main()

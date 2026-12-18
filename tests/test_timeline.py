import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from future_timeline.core import analyze, bucket, chart_svg, demo_events, enrich, filter_events
from future_timeline.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestTimeline(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_events())
        self.assertEqual(s["count"], 8)
        self.assertEqual((s["horizon_start"], s["horizon_end"]), (2027, 2060))
        self.assertEqual(s["events"][0]["title"], "Grid batteries cheaper than gas peakers")
        self.assertEqual(s["by_bucket"], {"near": 5, "mid": 3, "far": 0})
        self.assertEqual(s["widest_band"], "Four-day week in half of office jobs")
        self.assertEqual(s["strongest_signal"], "AI tutors as default homework help")
    def test_enrich_and_bucket(self):
        e = enrich(demo_events()[0])
        self.assertEqual(e["band_years"], 13)
        self.assertEqual(e["bucket"], "near")
        self.assertEqual(bucket(2035), "near"); self.assertEqual(bucket(2050), "mid"); self.assertEqual(bucket(2051), "far")
    def test_filter(self):
        self.assertEqual(len(filter_events(demo_events(), domain="ai")), 1)
        self.assertEqual(len(filter_events(demo_events(), bucket_="mid")), 3)
        self.assertEqual(len(filter_events(demo_events(), min_confidence=70)), 2)
    def test_errors(self):
        with self.assertRaises(ValueError): analyze([])
        with self.assertRaises(ValueError): analyze([dict(demo_events()[0], domain="magic")])
        with self.assertRaises(ValueError): analyze([dict(demo_events()[0], likely=2020)])
        with self.assertRaises(ValueError): analyze([dict(demo_events()[0], confidence=101)])
        with self.assertRaises(ValueError): analyze([dict(demo_events()[0], evidence=6)])
    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_events()), chart_svg(demo_events()))
        self.assertIn("uncertainty fan", chart_svg(demo_events()))
    def test_trilingual_page(self):
        for needle in ['"en":', '"pt":', '"es":', "localStorage", "ara2098-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"']:
            self.assertIn(needle, PAGE)
        for key in ["title", "subtitle", "fan", "indicators", "cards", "analyze", "limits"]:
            self.assertEqual(len(re.findall(r'"' + key + r'":', PAGE)), 3, key)
    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, txt, f)
    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/eventos.json"), encoding="utf-8") as fh:
            self.assertEqual(analyze(json.load(fh)["events"])["count"], 8)

if __name__ == "__main__":
    unittest.main()

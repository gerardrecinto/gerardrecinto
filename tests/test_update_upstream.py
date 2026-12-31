import io
import json
import re
import sys
import unittest
import urllib.error
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import draw_profile as draw  # noqa: E402
import update_upstream as up  # noqa: E402

PICKS = json.loads((ROOT / "data/featured.json").read_text())
MERGED = json.loads((ROOT / "data/merged.json").read_text())


def node(repo, number, merged=True, private=False):
    return {"number": number, "merged": merged, "mergedAt": "2026-12-01T00:00:00Z", "title": "t",
            "repository": {"nameWithOwner": repo, "isPrivate": private, "stargazerCount": 5, "owner": {"login": repo.split("/")[0]}}}


def pages(*groups, total=None):
    total = sum(map(len, groups)) if total is None else total
    replies = iter([{"search": {"issueCount": total, "nodes": g,
                                "pageInfo": {"hasNextPage": i < len(groups) - 1, "endCursor": str(i)}}}
                    for i, g in enumerate(groups)])
    return lambda *_: next(replies)


class Fetch(unittest.TestCase):
    def test_reads_every_page(self):
        got = up.fetch_merged(["me"], pages([node("b/b", 2)], [node("a/a", 1)]))
        self.assertEqual([p["repo"] for p in got], ["a/a", "b/b"])

    def test_rejects_bad_answers(self):
        for query in (pages([]), pages([node("a/a", 1)], total=2), pages([node("me/x", 1)]),
                      pages([node("a/a", 1, merged=False)]), pages([node("a/a", 1, private=True)])):
            with self.assertRaises(up.UpstreamError):
                up.fetch_merged(["me"], query)

    def test_missing_pr_is_looked_up(self):
        old = [{"repo": "a/a", "number": 1}]
        up.confirm_missing(old, [], lambda *_: {"repository": None})
        with self.assertRaises(up.UpstreamError):
            up.confirm_missing(old, [], lambda *_: {"repository": {"pullRequest": {"merged": True}}})


class Retry(unittest.TestCase):
    def call(self, *results):
        results, waits = iter(results), []

        def opener(*_, **__):
            result = next(results)
            if isinstance(result, Exception):
                raise result
            return io.BytesIO(json.dumps(result).encode())
        return lambda: up.graphql("q", {}, "t", opener, waits.append), waits

    def http(self, code, **headers):
        return urllib.error.HTTPError("u", code, "x", headers, None)

    def test_rate_limit_then_ok(self):
        call, waits = self.call(self.http(429, **{"Retry-After": "7"}), self.http(502), {"data": {"ok": 1}})
        self.assertEqual(call(), {"ok": 1})
        self.assertEqual(waits, [7, 10])

    def test_gives_up(self):
        call, _ = self.call(*[self.http(502)] * 4)
        self.assertRaises(up.UpstreamError, call)

    def test_bad_token_fails_at_once(self):
        call, waits = self.call(self.http(401))
        self.assertRaises(up.UpstreamError, call)
        self.assertEqual(waits, [])


class Output(unittest.TestCase):
    def test_free_slots_take_newest_big_code_fix(self):
        def pr(repo, day, title, big=True):
            return {"repo": repo, "number": day, "merged": f"2026-12-{day:02d}", "title": title, "big": big}
        picks = {"auto": 2, "featured": [{"repo": "p/inned"}], "also": []}
        got = up.auto_picks(picks, [pr("a/a", 1, "fix: keep `x`"), pr("b/b", 2, "docs: typo"), pr("c/c", 3, "small", False),
                                    pr("p/inned", 4, "no"), pr("d/d", 5, "[Fix #1] Fix " + "long " * 20)])
        self.assertEqual([p["repo"] for p in got], ["d/d", "a/a"])
        self.assertEqual(got[1]["short"], "Keep x")
        self.assertLessEqual(len(got[0]["short"]), up.SHORT)

    def test_picks_must_be_merged(self):
        up.check_picks(PICKS, MERGED)
        with self.assertRaises(up.UpstreamError):
            up.check_picks(PICKS, MERGED[1:-1])

    def test_checked_in_files_are_current(self):
        for name, content in up.build(ROOT, PICKS, MERGED).items():
            self.assertEqual((ROOT / name).read_text(), content, f"{name}: run scripts/update_upstream.py --offline")

    def test_svg_is_valid_small_and_text_fits(self):
        for theme in up.THEMES:
            image = up.svg(PICKS, theme)
            ET.fromstring(image)
            self.assertLess(len(image), 8000)
            self.assertIn("prefers-reduced-motion", image)
        for p in PICKS["featured"]:
            self.assertLessEqual(len(p["short"]), 46)

    def test_profile_art_is_current_and_valid(self):
        for name, content in draw.static_files().items():
            self.assertEqual((ROOT / name).read_text(), content, f"{name}: run scripts/draw_profile.py")
        for c in draw.COLORS.values():
            for image in (draw.banner(c), draw.barrier(c), draw.release(c), draw.activity(c, [0, 3, 90]), draw.activity(c, [0])):
                ET.fromstring(image)
                self.assertIn("prefers-reduced-motion", image)

    def test_readme_images_load_from_the_cdn(self):
        """raw.githubusercontent.com returns 503 on many uncached files, and relative links redirect to it."""
        links = re.findall(r'src(?:set)?="([^"]+)"', (ROOT / "README.md").read_text())
        self.assertTrue(links)
        for link in links:
            self.assertTrue(link.startswith("https://cdn.jsdelivr.net/gh/gerardrecinto/gerardrecinto@"), link)

    def test_new_image_gets_a_new_link(self):
        name = "docs/assets/upstream-dark.svg"
        one = up.stamp_images(ROOT, name, {name: "a"})
        self.assertRegex(one, r"\.svg\?v=\w{8}$")
        self.assertEqual(up.stamp_images(ROOT, one, {name: "a"}), one)
        self.assertNotEqual(up.stamp_images(ROOT, one, {name: "b"}), one)

    def test_missing_marker_fails(self):
        with self.assertRaises(up.UpstreamError):
            up.replace_block("no markers", "upstream-count", "x")


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Draw the slim profile animations in light and dark.

    python3 scripts/draw_profile.py            # banner, demo and release path into docs/assets
    GITHUB_TOKEN=$(gh auth token) python3 scripts/draw_profile.py --activity dist
"""
import html
import os
import sys
from pathlib import Path

from update_upstream import AUTHOR, ROOT, UpstreamError, graphql

SANS = '-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif'
MONO = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"DejaVu Sans Mono",monospace'
COLORS = {
    "light": {"text": "#1f2328", "muted": "#59636e", "line": "#d1d9e0", "panel": "#f6f8fa", "teal": "#0b7285",
              "blue": "#0969da", "violet": "#6d28d9", "ok": "#1a7f37", "bad": "#cf222e", "wave": ".16"},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1", "line": "#3d444d", "panel": "#151b23", "teal": "#2dd4bf",
             "blue": "#4493f8", "violet": "#a78bfa", "ok": "#3fb950", "bad": "#f85149", "wave": ".26"},
}
ROLES = ["Founder of Joltrin, guardrails for AI agents",
         "Kubernetes, Terraform, Go and CI/CD", "Almost six years at Qualcomm", "Merged fixes in Istio and Prometheus"]
STEPS = [("drop_prod_db", "blocked", "backup_validated missing"), ("validate_backup", "blocked", "backup_taken missing"),
         ("take_backup", "allowed", ""), ("validate_backup", "allowed", ""), ("drop_prod_db", "allowed", "")]
CALENDAR = """query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{
weeks{contributionDays{contributionCount}}}}}}"""


def frame(width, height, title, desc, style, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
            f'role="img" aria-labelledby="t d">\n<title id="t">{html.escape(title)}</title>\n'
            f'<desc id="d">{html.escape(desc)}</desc>\n<style>\n{style}\n</style>\n' + "\n".join(body) + "\n</svg>\n")


def banner(c):
    """Name, one role at a time, three slow waves."""
    each, n = 3.6, len(ROLES)
    show = 100 / n
    style = f"""text{{font-family:{SANS};text-anchor:middle}}
.n{{font-size:38px;font-weight:800;fill:url(#g)}}.r{{font-size:22px;font-weight:600;fill:{c['muted']}}}
.a{{opacity:0;animation:r {each * n:g}s cubic-bezier(.2,.8,.2,1) infinite both}}.still{{display:none}}
.w{{animation:w 14s linear infinite}}.x{{animation-duration:22s;animation-direction:reverse}}.y{{animation-duration:32s}}
@keyframes r{{0%{{opacity:0;transform:translateY(14px)}}3%,{show - 3:g}%{{opacity:1;transform:none}}{show:g}%,100%{{opacity:0;transform:translateY(-14px)}}}}
@keyframes w{{to{{transform:translateX(-320px)}}}}
@media (prefers-reduced-motion:reduce){{.a{{display:none}}.still{{display:inline}}.w{{animation:none}}}}"""
    body = [f'<defs><linearGradient id="g"><stop stop-color="{c["teal"]}"/><stop offset=".55" stop-color="{c["blue"]}"/>'
            f'<stop offset="1" stop-color="{c["violet"]}"/></linearGradient></defs>']
    for cls, y, rise, color in (("w y", 112, 22, "violet"), ("w x", 118, 18, "blue"), ("w", 124, 14, "teal")):
        body.append(f'<path class="{cls}" fill="{c[color]}" fill-opacity="{c["wave"]}" '
                    f'd="M0 {y}Q80 {y - rise} 160 {y}T320 {y}T480 {y}T640 {y}T800 {y}T960 {y}V140H0Z"/>')
    body.append('<text class="n" x="320" y="44">Gerard Louis Recinto</text>')
    body += [f'<text class="r a" x="320" y="78" style="animation-delay:{i * each:g}s">{html.escape(r)}</text>'
             for i, r in enumerate(ROLES)]
    body.append(f'<text class="r still" x="320" y="78">{html.escape(ROLES[0])}</text>')
    return frame(640, 140, "Gerard Louis Recinto", ". ".join(ROLES) + ".", style, body)


def barrier(c):
    """Joltrin's gate, one step per line."""
    style = f"""text{{font:500 17px {MONO};fill:{c['text']}}}
.blocked{{fill:{c['bad']};font-weight:700}}.allowed{{fill:{c['ok']};font-weight:700}}.m{{fill:{c['muted']}}}
g{{animation:12s linear infinite both}}
""" + "\n".join(f"@keyframes s{i}{{0%,{4 + i * 13}%{{opacity:0}}{6 + i * 13}%,95%{{opacity:1}}100%{{opacity:0}}}}.s{i}{{animation-name:s{i}}}"
                for i in range(len(STEPS))) + "\n@media (prefers-reduced-motion:reduce){g{animation:none}}"
    body = [f'<rect width="640" height="156" rx="8" fill="{c["panel"]}"/>']
    for i, (step, verdict, why) in enumerate(STEPS):
        y = 32 + i * 27
        body.append(f'<g class="s{i}"><text x="18" y="{y}">{step}</text><text class="{verdict}" x="196" y="{y}">{verdict}</text>'
                    f'<text class="m" x="290" y="{y}">{why}</text></g>')
    say = " ".join(f"{s} is {v}{', ' + w if w else ''}." for s, v, w in STEPS)
    return frame(640, 156, "Joltrin gate demo", say, style, body)


def release(c):
    """A change walks to canary, fails, rolls back, then goes live."""
    stops = ["push", "build", "sign", "sync", "canary", "live"]
    gap, y = 108, 20
    marks = [(0, 0, "blue"), (32, 4, "blue"), (35, 4, "bad"), (42, 4, "bad"), (50, 3, "bad"), (54, 3, "blue"),
             (66, 4, "blue"), (76, 5, "ok"), (94, 5, "ok")]
    keys = "".join(f"{p}%{{transform:translateX({s * gap}px);fill:{c[k]};opacity:1}}" for p, s, k in marks)
    style = f"""text{{font:600 18px {SANS};fill:{c['text']};text-anchor:middle}}
.d{{fill:{c['ok']};transform:translateX({5 * gap}px);animation:d 12s ease-in-out infinite}}
@keyframes d{{{keys}97%{{transform:translateX({5 * gap}px);fill:{c['ok']};opacity:0}}98%,100%{{transform:none;fill:{c['blue']};opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.d{{animation:none}}}}"""
    body = [f'<path d="M50 {y}H{50 + 5 * gap}" stroke="{c["line"]}" stroke-width="3"/>']
    for i, s in enumerate(stops):
        x = 50 + i * gap
        body.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{c["panel"]}" stroke="{c["muted"]}" stroke-width="2"/>'
                    f'<text x="{x}" y="54">{s}</text>')
    body.append(f'<circle class="d" cx="50" cy="{y}" r="9"/>')
    return frame(640, 66, "Release path", "Push, build, sign, sync, canary, live. A failed canary rolls back before the next try.", style, body)


def activity(c, weeks):
    """One 3D bar per week, with a slow ripple."""
    top, base, step = max(max(weeks), 1), 92, 624 / len(weeks)
    w = step * .58
    style = (".b{animation:b 5s ease-in-out infinite}@keyframes b{0%,30%,100%{transform:none}15%{transform:translateY(-7px)}}\n"
             "@media (prefers-reduced-motion:reduce){.b{animation:none}}")
    body = []
    for i, count in enumerate(weeks):
        h, x = 3 + 72 * (count / top) ** .5, 6 + i * step
        y, d = base - h, w * .5
        color = c["teal"] if count else c["line"]
        body.append(f'<g class="b" style="animation-delay:{i * .06:.2f}s" fill="{color}">'
                    f'<path fill-opacity=".85" d="M{x:.1f} {y:.1f}h{w:.1f}V{base}h-{w:.1f}Z"/>'
                    f'<path fill-opacity=".5" d="M{x + w:.1f} {y:.1f}l{d:.1f} -{d:.1f}V{base - d:.1f}l-{d:.1f} {d:.1f}Z"/>'
                    f'<path d="M{x:.1f} {y:.1f}l{d:.1f} -{d:.1f}h{w:.1f}l-{d:.1f} {d:.1f}Z"/></g>')
    return frame(640, 98, "Weekly GitHub contributions", f"{len(weeks)} weeks, one bar each. Taller means more contributions.", style, body)


def static_files():
    return {f"docs/assets/{name}-{theme}.svg": draw(c) for theme, c in COLORS.items()
            for name, draw in (("banner", banner), ("barrier", barrier), ("release", release))}


def main(argv):
    if argv[:1] != ["--activity"]:
        for name, content in static_files().items():
            (ROOT / name).write_text(content)
        return 0
    if len(argv) < 2 or not os.environ.get("GITHUB_TOKEN"):
        print("usage: GITHUB_TOKEN=... draw_profile.py --activity OUTPUT_DIR", file=sys.stderr)
        return 1
    try:
        data = graphql(CALENDAR, {"login": AUTHOR}, os.environ["GITHUB_TOKEN"])
        found = data["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    except (UpstreamError, KeyError, TypeError) as err:
        print(f"error: no contribution data: {err}. Nothing was written.", file=sys.stderr)
        return 1
    weeks = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in found]
    out = Path(argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for theme, c in COLORS.items():
        (out / f"activity-{theme}.svg").write_text(activity(c, weeks))
    print(f"{len(weeks)} weeks, {sum(weeks)} contributions")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

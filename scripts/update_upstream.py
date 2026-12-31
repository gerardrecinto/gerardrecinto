#!/usr/bin/env python3
"""Refresh the merged upstream numbers, list and animation from GitHub.

data/featured.json is hand picked and never written here. Its "auto" slots are filled
with the newest merged code fixes in repositories with 1,000+ stars.
data/merged.json, the README blocks and the SVGs are generated.
If GitHub can't give a complete answer, this exits 1 and writes nothing.

    GITHUB_TOKEN=$(gh auth token) python3 scripts/update_upstream.py
    python3 scripts/update_upstream.py --offline   # redraw from data/merged.json
"""
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUTHOR = "gerardrecinto"
API = "https://api.github.com/graphql"
BIG, SHORT = 1000, 46  # stars that count as a big project, longest line that fits the animation
SEARCH = """query($q:String!,$after:String){search(query:$q,type:ISSUE,first:50,after:$after){
issueCount pageInfo{hasNextPage endCursor}
nodes{... on PullRequest{number title merged mergedAt
repository{nameWithOwner isPrivate stargazerCount owner{login}}}}}}"""
LOOKUP = """query($owner:String!,$name:String!,$number:Int!){
repository(owner:$owner,name:$name){pullRequest(number:$number){merged}}}"""


class UpstreamError(Exception):
    pass


def graphql(query, variables, token, opener=urllib.request.urlopen, sleep=time.sleep):
    """POST a query. Retry rate limits, 5xx and network errors, then give up."""
    body = json.dumps({"query": query, "variables": variables}).encode()
    headers = {"Authorization": f"Bearer {token}", "Content-Type": "application/json",
               "User-Agent": "profile-readme"}
    problem = ""
    for attempt in range(4):
        wait = 5 * 2 ** attempt
        try:
            with opener(urllib.request.Request(API, body, headers), timeout=30) as res:
                reply = json.load(res)
            errors = reply.get("errors") or []
            if not errors:
                return reply["data"]
            if all(e.get("type") == "NOT_FOUND" for e in errors):
                return reply.get("data") or {}
            problem = errors[0].get("message", "unknown GraphQL error")
        except urllib.error.HTTPError as err:
            if err.code not in (403, 429) and err.code < 500:
                raise UpstreamError(f"GitHub returned {err.code}") from err
            problem = f"GitHub returned {err.code}"
            wait = min(int(err.headers.get("Retry-After") or wait), 60)
        except (OSError, ValueError) as err:
            problem = str(err)
        if attempt < 3:
            sleep(wait)
    raise UpstreamError(f"gave up after 4 tries: {problem}")


def fetch_merged(exclude, query=graphql, token=""):
    """Every merged public PR by AUTHOR outside the excluded owners."""
    q = " ".join([f"is:pr is:merged is:public author:{AUTHOR}"] + [f"-user:{o}" for o in exclude])
    found, after, seen, total = {}, None, 0, 0
    while True:
        page = query(SEARCH, {"q": q, "after": after}, token)["search"]
        total = page["issueCount"]
        for pr in page["nodes"]:
            seen += 1
            repo = pr["repository"]
            if not pr["merged"] or repo["isPrivate"] or repo["owner"]["login"] in exclude:
                raise UpstreamError(f"search returned a PR it should not: {repo['nameWithOwner']}#{pr['number']}")
            found[(repo["nameWithOwner"], pr["number"])] = {"merged": pr["mergedAt"][:10], "title": pr["title"],
                                                           "big": repo["stargazerCount"] >= BIG}
        if not page["pageInfo"]["hasNextPage"]:
            break
        after = page["pageInfo"]["endCursor"]
    if not found or seen != total:
        raise UpstreamError(f"search was incomplete: got {seen} of {total}")
    return [{"repo": r, "number": n, **info}
            for (r, n), info in sorted(found.items(), key=lambda i: (i[0][0].lower(), i[0][1]))]


def confirm_missing(old, new, query=graphql, token=""):
    """Search sometimes skips results. Look up each PR that vanished before dropping it."""
    now = {(p["repo"], p["number"]) for p in new}
    for pr in old:
        if (pr["repo"], pr["number"]) in now:
            continue
        owner, name = pr["repo"].split("/")
        data = query(LOOKUP, {"owner": owner, "name": name, "number": pr["number"]}, token)
        hit = ((data.get("repository") or {}).get("pullRequest") or {})
        if hit.get("merged"):
            raise UpstreamError(f"search skipped {pr['repo']}#{pr['number']}, which is still merged")


def check_picks(picks, merged):
    have = {(p["repo"], p["number"]) for p in merged}
    for pick in picks["featured"] + picks["also"]:
        if (pick["repo"], pick["number"]) not in have:
            raise UpstreamError(f"{pick['repo']}#{pick['number']} is in featured.json but is not a merged PR")


def auto_picks(picks, merged):
    """Fill the free slots: newest code fix per big repository that isn't already listed."""
    taken = {p["repo"] for p in picks["featured"] + picks["also"]}
    out = []
    for pr in sorted(merged, key=lambda p: p["merged"], reverse=True):
        if len(out) == picks.get("auto", 0):
            break
        title = re.sub(r"^(\[[^\]]*\]\s*|\w+(\([^)]*\))?!?:\s*)+", "", pr.get("title", "")).replace("`", "")
        if not pr.get("big") or pr["repo"] in taken or re.search(r"(?i)\b(docs?|readme|typo|bump|ci)\b", pr.get("title", "")):
            continue
        taken.add(pr["repo"])
        title = title[:1].upper() + title[1:]
        short = title if len(title) <= SHORT else title[:SHORT - 1].rsplit(" ", 1)[0] + "…"
        out.append({"repo": pr["repo"], "number": pr["number"], "name": pr["repo"].split("/")[1],
                    "short": short, "detail": title + ".",
                    **picks.get("text", {}).get(f"{pr['repo']}#{pr['number']}", {})})
    return out


def url(pick):
    return f"https://github.com/{pick['repo']}/pull/{pick['number']}"


def totals(merged):
    return len(merged), len({p["repo"] for p in merged})


def count_block(merged, picks):
    prs, repos = totals(merged)
    q = " ".join([f"author:{AUTHOR} is:pr is:merged"] + [f"-user:{o}" for o in picks["exclude_owners"]])
    link = "https://github.com/search?type=pullrequests&q=" + urllib.parse.quote_plus(q)
    return f"**[{prs} merged PRs across {repos} external repositories]({link}).**"


def list_block(picks):
    rows = [f"- **[{p['name']} #{p['number']}]({url(p)})**: {p['detail']}" for p in picks["featured"]]
    also = " · ".join(f"[{p['name']}]({url(p)})" for p in picks["also"])
    return "\n".join(rows) + f"\n\nSmaller fixes, docs and CI, also merged: {also}"


def replace_block(text, name, body):
    pattern = re.compile(rf"(<!-- {name}:start -->).*?(<!-- {name}:end -->)", re.S)
    out, hits = pattern.subn(lambda m: f"{m[1]}\n{body}\n{m[2]}", text)
    if hits != 1:
        raise UpstreamError(f"README needs exactly one {name} block, found {hits}")
    return out


def stamp_images(root, readme, files):
    """Put a content hash on each image link. Browsers keep these images for 7 days, so a new image needs a new link."""
    def link(m):
        content = files.get(m[1]) or (root / m[1]).read_text()
        return f"{m[1]}?v={hashlib.sha256(content.encode()).hexdigest()[:8]}"
    return re.sub(r"(docs/assets/[\w-]+\.svg)(?:\?v=\w+)?", link, readme)


THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e", "line": "#d1d9e0", "accent": "#0969da", "ok": "#1a7f37", "band": "#f6f8fa"},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1", "line": "#3d444d", "accent": "#4493f8", "ok": "#3fb950", "band": "#151b23"},
}
ROW, TOP, WIDTH, HOLD = 62, 8, 560, 2.5


def svg(picks, theme):
    """One row per PR. A band glides down the list and back to the top. All text is always visible."""
    c, rows = THEMES[theme], picks["featured"]
    n = len(rows)
    height, cycle = TOP * 2 + ROW * n, HOLD * n
    step = 100 / n
    frames = []
    for i in range(n):
        frames.append(f"{i * step:.2f}%,{(i + 1) * step - 4:.2f}%{{transform:translateY({i * ROW}px)}}")
    frames.append("100%{transform:translateY(0)}")
    say = " ".join(f"{p['name']} #{p['number']}: {p['short']}." for p in rows)
    font = '-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif'
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="t d">',
        '<title id="t">Pull requests merged upstream</title>',
        f'<desc id="d">{html.escape(say)}</desc>',
        "<style>",
        f".n{{font:600 20px {font};fill:{c['text']}}}",
        f".s{{font:400 18px {font};fill:{c['muted']}}}",
        f".k{{font:500 17px {font};fill:{c['ok']}}}",
        f".b{{animation:b {cycle:g}s cubic-bezier(.4,0,.2,1) infinite}}",
        f"@keyframes b{{{''.join(frames)}}}",
        f".h{{transform-origin:18px 0;animation:h {HOLD:g}s linear infinite}}",
        f"@keyframes h{{0%{{transform:scaleX(0)}}{100 * (step - 4) / step:.0f}%,100%{{transform:scaleX(1)}}}}",
        "@media (prefers-reduced-motion:reduce){.b{display:none}}",
        "</style>",
        f'<g class="b"><rect x="0" y="{TOP}" width="{WIDTH}" height="{ROW}" rx="6" fill="{c["band"]}"/>'
        f'<rect x="0" y="{TOP + 10}" width="3" height="{ROW - 20}" rx="1.5" fill="{c["accent"]}"/>'
        f'<rect class="h" x="18" y="{TOP + ROW - 3}" width="{WIDTH - 36}" height="2" rx="1" fill="{c["accent"]}"/></g>',
    ]
    for i, p in enumerate(rows):
        y = TOP + i * ROW
        if i:
            out.append(f'<path d="M18 {y}H{WIDTH - 18}" stroke="{c["line"]}" stroke-opacity=".6"/>')
        out.append(f'<text class="n" x="18" y="{y + 26}">{html.escape(p["name"])}</text>')
        out.append(f'<text class="k" x="{WIDTH - 18}" y="{y + 26}" text-anchor="end">#{p["number"]} merged</text>')
        out.append(f'<text class="s" x="18" y="{y + 49}">{html.escape(p["short"])}</text>')
    return "\n".join(out + ["</svg>"]) + "\n"


def build(root, picks, merged):
    """Return {path: content} for every generated file."""
    picks = {**picks, "featured": picks["featured"] + auto_picks(picks, merged)}
    readme = (root / "README.md").read_text()
    readme = replace_block(readme, "upstream-count", count_block(merged, picks))
    readme = replace_block(readme, "upstream-list", list_block(picks))
    lines = ",\n".join("  " + json.dumps(p) for p in merged)
    files = {"README.md": readme, "data/merged.json": f"[\n{lines}\n]\n"}
    for theme in THEMES:
        files[f"docs/assets/upstream-{theme}.svg"] = svg(picks, theme)
    files["README.md"] = stamp_images(root, readme, files)
    return files


def main(argv):
    picks = json.loads((ROOT / "data/featured.json").read_text())
    saved = ROOT / "data/merged.json"
    old = json.loads(saved.read_text()) if saved.exists() else []
    try:
        if "--offline" in argv:
            merged = old
        else:
            token = os.environ.get("GITHUB_TOKEN")
            if not token:
                raise UpstreamError("set GITHUB_TOKEN, for example GITHUB_TOKEN=$(gh auth token)")
            merged = fetch_merged(picks["exclude_owners"], token=token)
            confirm_missing(old, merged, token=token)
        check_picks(picks, merged)
        files = build(ROOT, picks, merged)
    except UpstreamError as err:
        print(f"error: {err}. Nothing was changed.", file=sys.stderr)
        return 1
    changed = []
    for name, content in files.items():
        path = ROOT / name
        if not path.exists() or path.read_text() != content:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
            changed.append(name)
    prs, repos = totals(merged)
    print(f"{prs} merged PRs in {repos} repositories. Changed: {', '.join(changed) or 'nothing'}")
    before = {p["repo"] for p in old}
    for repo in sorted({p["repo"] for p in merged} - before if old else ()):
        print(f"New repository: {repo}. Worth a spot in data/featured.json?")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

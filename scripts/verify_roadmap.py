"""Validate repository integrity: numbering, duplicates, stars, tests, links, and sync."""

import argparse
import glob
import gzip
import json
import os
import re
import sys
import urllib.request
from collections import defaultdict
from urllib.parse import urlparse

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BARE_SOURCES = {"CF", "CSES", "LC", "SPOJ"}
STALE_MARKERS = ("🏆", "⭐", "🔴", "🟠", "🟡", "🟢", "✅", "(from Tier")


def normalize_url(url: str) -> str:
    """Canonicalize problem URLs across platforms to detect duplicates."""
    p = urlparse(url.strip())
    host = p.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = p.path.rstrip("/")
    if host == "codeforces.com":
        m1 = re.match(r"^/problemset/problem/(\d+)/([A-Za-z0-9]+)$", path)
        m2 = re.match(r"^/contest/(\d+)/problem/([A-Za-z0-9]+)$", path)
        if m1:
            return f"cf:{m1.group(1)}/{m1.group(2).upper()}"
        if m2:
            return f"cf:{m2.group(1)}/{m2.group(2).upper()}"
    return f"{host}{path}" + (f"?{p.query}" if p.query else "")


def audit_local() -> tuple[list[str], list[dict]]:
    """Run all offline structural, count, star-floor, link-hygiene, and sync checks."""
    errors: list[str] = []
    all_problems: list[dict] = []
    tier_files = sorted(glob.glob(os.path.join(ROOT_DIR, "tier_*.md")))
    if len(tier_files) != 10:
        errors.append(f"Expected 10 tier files, found {len(tier_files)}")

    tier_counts: dict[int, int] = {}
    test_counts: dict[int, int] = {}

    for tf in tier_files:
        bname = os.path.basename(tf)
        tnum = int(re.search(r"tier_(\d+)_", bname).group(1))
        with open(tf, "r", encoding="utf-8") as f:
            content = f.read()
        lines = content.splitlines()

        for marker in STALE_MARKERS:
            if marker in content:
                errors.append(f"{bname}: contains stale marker {marker!r}")

        expected_sec = 1
        table_mode = None
        expected_row = 1
        tier_count = 0
        test_count = 0
        claimed_total = None
        current_sec = None
        sec_stars: dict[str, int] = {}
        seen_checkpoint_heading = False

        for lineno, line in enumerate(lines, 1):
            if line.startswith("## "):
                if line == f"## Tier {tnum} Self-Audit & Checkpoint Test":
                    seen_checkpoint_heading = True
                    table_mode = None
                    continue
                if not line.startswith("## Tier"):
                    m_sec = re.match(r"^##\s+(\d+)\.(\d+)\s+.+\s+\[P[1-4]\]\s*$", line)
                    if not m_sec:
                        errors.append(f"{bname}:{lineno}: malformed section heading: {line!r}")
                    else:
                        sec_tier, sec_idx = int(m_sec.group(1)), int(m_sec.group(2))
                        if sec_tier != tnum or sec_idx != expected_sec:
                            errors.append(
                                f"{bname}:{lineno}: expected section {tnum}.{expected_sec}, got {sec_tier}.{sec_idx}"
                            )
                        expected_sec += 1
                        current_sec = line.strip()
                        sec_stars[current_sec] = 0
                table_mode = None
                continue

            if line.startswith("| # | Problem"):
                table_mode = "curr"
                expected_row = 1
                continue
            if line.startswith("| Test # | Problem"):
                table_mode = "test"
                expected_row = 1
                continue
            if re.match(r"^\|(?:\s*:?-+:?\s*\|)+\s*$", line):
                continue

            if table_mode:
                if line.startswith("|"):
                    parts = [p.strip() for p in line.split("|")[1:-1]]
                    if len(parts) != 4:
                        errors.append(f"{bname}:{lineno}: expected 4 columns, got {len(parts)}")
                        continue
                    idx_s, prob_col, src_col, tail_col = parts
                    if not idx_s.isdigit() or int(idx_s) != expected_row:
                        errors.append(f"{bname}:{lineno}: expected #{expected_row}, got #{idx_s}")
                    if idx_s.isdigit():
                        expected_row = int(idx_s) + 1

                    m_link = re.search(r"\[([^\]]+)\]\(([^)]+)\)", prob_col)
                    if not m_link:
                        errors.append(f"{bname}:{lineno}: missing markdown link in {prob_col!r}")
                        continue
                    title, url = m_link.group(1).strip(), m_link.group(2).strip()
                    if not url.startswith("https://"):
                        errors.append(f"{bname}:{lineno}: non-HTTPS URL {url!r}")
                    if src_col in BARE_SOURCES or not src_col:
                        errors.append(f"{bname}:{lineno}: bare/missing Source {src_col!r}")
                    if not tail_col:
                        errors.append(f"{bname}:{lineno}: empty trailing column")

                    if table_mode == "curr":
                        tier_count += 1
                        if "★" in prob_col and current_sec:
                            sec_stars[current_sec] += 1
                    else:
                        test_count += 1

                    all_problems.append({
                        "tier": tnum,
                        "file": bname,
                        "line": lineno,
                        "title": title,
                        "url": url,
                        "source": src_col,
                        "kind": table_mode,
                        "starred": "★" in prob_col,
                    })
                else:
                    table_mode = None

            m_tot = re.search(r"\*\*Total problems in Tier (\d+):\s*~?(\d+)\*\*", line)
            if m_tot:
                claimed_total = int(m_tot.group(2))

        tier_counts[tnum] = tier_count
        test_counts[tnum] = test_count
        if claimed_total != tier_count:
            errors.append(
                f"{bname}: Total problems claim={claimed_total}, actual rows={tier_count}"
            )
        for sec_name, sc in sec_stars.items():
            if sc < 2:
                errors.append(f"{bname}: section '{sec_name}' has only {sc} starred problems (min 2)")
        if tnum <= 6:
            if not seen_checkpoint_heading:
                errors.append(f"{bname}: missing '## Tier {tnum} Self-Audit & Checkpoint Test'")
            if test_count != 5:
                errors.append(f"{bname}: expected 5 checkpoint test rows, got {test_count}")

    # Duplicate normalized URLs across ALL curriculum and checkpoint test problems
    by_url = defaultdict(list)
    for p in all_problems:
        by_url[normalize_url(p["url"])].append(p)
    for nu, items in sorted(by_url.items()):
        if len(items) > 1:
            locs = ", ".join(f"{x['file']}:{x['line']}" for x in items)
            errors.append(f"Duplicate URL {nu}: {locs}")

    # Check README and ultimate_roadmap.md sync
    total = sum(tier_counts.values())
    total_tests = sum(test_counts.values())
    with open(os.path.join(ROOT_DIR, "README.md"), "r", encoding="utf-8") as f:
        readme = f.read()
    if f"Problems-{total}-orange.svg" not in readme:
        errors.append(f"README.md badge does not match total={total}")
    if f"**{total} curated practice problems**" not in readme:
        errors.append(f"README.md prose count does not match total={total}")

    with open(os.path.join(ROOT_DIR, "ultimate_roadmap.md"), "r", encoding="utf-8") as f:
        ultimate = f.read()
    if f"| | | | **Total** | **{total}** | **{total_tests}** |" not in ultimate:
        errors.append(
            f"ultimate_roadmap.md index total does not match total={total}, tests={total_tests}"
        )
    for tnum, cnt in tier_counts.items():
        if not re.search(rf"^\|\s*{tnum}\s*\|.*\|\s*{cnt}\s*\|", ultimate, re.M):
            errors.append(f"ultimate_roadmap.md index count mismatch for Tier {tnum} (expected {cnt})")

    return errors, all_problems


def audit_online(problems: list[dict]) -> list[str]:
    """Verify problem IDs/titles/slugs against CF API, CSES index, AtCoder, and Yosupo."""
    errors: list[str] = []

    def fetch_text(url: str) -> str:
        req = urllib.request.Request(
            url, headers={"User-Agent": "roadmap-verifier/1.0", "Accept-Encoding": "gzip"}
        )
        with urllib.request.urlopen(req, timeout=25) as r:
            raw = r.read()
            if r.info().get("Content-Encoding") == "gzip" or raw[:2] == b"\x1f\x8b":
                raw = gzip.decompress(raw)
            return raw.decode("utf-8", errors="replace")

    cf_data = json.loads(fetch_text("https://codeforces.com/api/problemset.problems"))
    cf_map = {(str(p["contestId"]), p["index"].upper()): p for p in cf_data["result"]["problems"]}

    cses_html = fetch_text("https://cses.fi/problemset/")
    cses_map = {
        m.group(1): m.group(2).strip()
        for m in re.finditer(r'href="/problemset/task/(\d+)"[^>]*>([^<]+)<', cses_html)
    }

    ac_probs = json.loads(fetch_text("https://kenkoooo.com/atcoder/resources/problems.json"))
    ac_map = {p["id"]: p for p in ac_probs}

    yosupo_tree = json.loads(
        fetch_text("https://api.github.com/repos/yosupo06/library-checker-problems/git/trees/master?recursive=1")
    )["tree"]
    yosupo_slugs = {
        item["path"].split("/")[-2]
        for item in yosupo_tree
        if item["path"].endswith("/info.toml") and len(item["path"].split("/")) == 3
    }

    def norm(s: str) -> str:
        return re.sub(r"[^a-z0-9]+", "", s.lower())

    for p in problems:
        u = p["url"]
        if "codeforces.com" in u:
            m = re.search(r"/(?:problemset/problem|contest)/(\d+)/(?:problem/)?([A-Za-z0-9]+)", u)
            if not m:
                errors.append(f"{p['file']}:{p['line']}: non-problemset CF URL {u}")
                continue
            key = (m.group(1), m.group(2).upper())
            info = cf_map.get(key)
            if not info:
                errors.append(f"{p['file']}:{p['line']}: CF {key[0]}{key[1]} not in CF API")
            else:
                claimed = re.sub(r"\s*\([^)]*\)\s*$", "", p["title"]).strip()
                if norm(claimed) not in norm(info["name"]) and norm(info["name"]) not in norm(claimed):
                    errors.append(
                        f"{p['file']}:{p['line']}: CF title mismatch '{p['title']}' != '{info['name']}'"
                    )
        elif "cses.fi" in u:
            m = re.search(r"/task/(\d+)", u)
            tid = m.group(1) if m else ""
            if tid not in cses_map:
                errors.append(f"{p['file']}:{p['line']}: CSES {tid} not found")
            else:
                claimed = re.sub(r"\s*\([^)]*\)\s*$", "", p["title"]).strip()
                if norm(claimed) not in norm(cses_map[tid]) and norm(cses_map[tid]) not in norm(claimed):
                    errors.append(
                        f"{p['file']}:{p['line']}: CSES {tid} mismatch '{p['title']}' != '{cses_map[tid]}'"
                    )
        elif "judge.yosupo.jp" in u:
            slug = u.rstrip("/").split("/problem/")[-1]
            if slug not in yosupo_slugs:
                errors.append(f"{p['file']}:{p['line']}: Yosupo slug '{slug}' not found")
        elif "atcoder.jp" in u:
            m = re.search(r"/contests/([^/]+)/tasks/([^/?#]+)", u)
            pid = m.group(2) if m else ""
            if pid not in ac_map:
                errors.append(f"{p['file']}:{p['line']}: AtCoder task {pid} not in Kenkoooo API")
            else:
                claimed = re.sub(r"\s*\([^)]*\)\s*$", "", p["title"]).strip()
                if norm(claimed) not in norm(ac_map[pid]["name"]) and norm(ac_map[pid]["name"]) not in norm(claimed):
                    errors.append(
                        f"{p['file']}:{p['line']}: AtCoder title mismatch '{p['title']}' != '{ac_map[pid]['name']}'"
                    )
        elif "usaco.org" in u:
            try:
                body = fetch_text(u)
                if "Problem " not in body:
                    errors.append(f"{p['file']}:{p['line']}: USACO page missing problem body: {u}")
            except Exception as exc:
                errors.append(f"{p['file']}:{p['line']}: USACO fetch error ({exc}) for {u}")
        elif "geeksforgeeks.org" in u:
            try:
                fetch_text(u)
            except Exception as exc:
                errors.append(f"{p['file']}:{p['line']}: GFG fetch error ({exc}) for {u}")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--online", action="store_true", help="Also verify CF/CSES/AtCoder/Yosupo IDs online")
    args = parser.parse_args()

    errors, problems = audit_local()
    if args.online:
        errors.extend(audit_online(problems))

    curr = [p for p in problems if p["kind"] == "curr"]
    tests = [p for p in problems if p["kind"] == "test"]
    starred = sum(1 for p in curr if p["starred"])

    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors:
            print("  -", e)
        sys.exit(1)
    print(
        f"PASSED: {len(curr)} practice ({starred}/{len(curr)} starred = {starred*100/len(curr):.1f}%) + {len(tests)} checkpoint test problems verified cleanly."
    )


if __name__ == "__main__":
    main()

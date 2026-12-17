"""Build ultimate_roadmap.md and sync problem counts across tier files and README."""

import glob
import os
import re

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TIER_META = [
    (1, "Newbie", "< 1200", "I/O, Math, Strings, Arrays, Sorting, Simulation, Intro Greedy, Recursion, Parity"),
    (2, "Pupil", "1200 – 1399", "Prefix Sums, Two Pointers, Stacks/Queues, Hash Maps, Binary Search, Bitwise Independence, Number Theory, Complete Search, Invariants"),
    (3, "Specialist", "1400 – 1599", "BS on Answer, Intervals/Sorting, DFS & Permutation Cycles, Trees, BFS, Intro DP, Greedy/Heaps, 2D DP, Combinatorics & Contribution, DSU, Constructive, MITM"),
    (4, "Expert", "1600 – 1899", "Structural/Hybrid Thinking, Shortest Paths, Knapsack, Topo Sort & DAG DP, MST/Bridges/Euler, LIS/Interval DP, KMP/Z/Trie, Modular Combinatorics, Games, Interactive/MITM"),
    (5, "Candidate Master", "1900 – 2099", "Segment Tree, BIT, Bitmask DP, Tree DP, LCA/Binary Lifting, Sparse Table, Digit DP, Probability DP, Mono Deque, PBDS"),
    (6, "Master", "2100 – 2299", "Lazy SegTree, Euler Tour/Sack, Re-rooting DP, SOS DP, SCCs/2-SAT, Inclusion-Exclusion, Matrix Exp, Centroid Decomp, Regret Greedy"),
    (7, "International Master", "2300 – 2399", "Mo's Algorithm, HLD, Persistent Data Structures, D&C/Knuth DP, Suffix Array, Aho-Corasick, Geometry, Sweep Line"),
    (8, "Grandmaster", "2400 – 2599", "Max Flow/Min Cut, Bipartite Matching, FFT/NTT, CHT/Li Chao, Suffix Automaton, Linear Algebra/XOR Basis, Burnside, MCMF"),
    (9, "International Grandmaster", "2600 – 2899", "Alien's Trick (WQS), Generating Functions/FPS, Link-Cut Trees, Lagrange Interpolation, Advanced Geometry/NT, Sprague-Grundy"),
    (10, "Legendary Grandmaster", "3000+", "General Matching/Matroids, ETT/Rollback DSU, Eertree, Randomized/Treaps, Subset Sum Convolution, Wavelet Trees"),
]


def count_tier_problems(path: str) -> tuple[int, int]:
    """Count (curriculum_count, checkpoint_test_count) in a tier file."""
    curr_count = 0
    test_count = 0
    mode = None
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("| # | Problem"):
                mode = "curr"
                continue
            if line.startswith("| Test # | Problem"):
                mode = "test"
                continue
            if re.match(r"^\|(?:\s*:?-+:?\s*\|)+\s*$", line):
                continue
            if mode:
                if line.startswith("|"):
                    parts = [p.strip() for p in line.split("|")[1:-1]]
                    if len(parts) == 4 and parts[0].isdigit():
                        if mode == "curr":
                            curr_count += 1
                        else:
                            test_count += 1
                else:
                    mode = None
    return curr_count, test_count


def sync_tier_total_line(path: str, tier_num: int, count: int) -> None:
    """Update the '**Total problems in Tier X: N**' line in a tier file if stale."""
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    updated = re.sub(
        rf"\*\*Total problems in Tier {tier_num}:\s*~?\d+\*\*",
        f"**Total problems in Tier {tier_num}: {count}**",
        content,
    )
    if updated != content:
        with open(path, "w", encoding="utf-8") as f:
            f.write(updated)


def sync_readme(total_problems: int, total_tests: int) -> None:
    """Update the problem count badge and prose summary in README.md."""
    readme_path = os.path.join(ROOT_DIR, "README.md")
    with open(readme_path, "r", encoding="utf-8") as f:
        content = f.read()
    content = re.sub(
        r"Problems-~?\d+-orange\.svg",
        f"Problems-{total_problems}-orange.svg",
        content,
    )
    content = re.sub(
        r"\*\*~?\d+ curated practice problems\*\*",
        f"**{total_problems} curated practice problems**",
        content,
    )
    content = re.sub(
        r"\*\*~?\d+ blind checkpoint(?: test)? problems\*\*",
        f"**{total_tests} blind checkpoint problems**",
        content,
    )
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(content)


def build_header(tier_files: list[str], counts: dict[int, int], test_counts: dict[int, int]) -> str:
    """Construct the consolidated roadmap header with dynamic counts."""
    total = sum(counts.values())
    total_tests = sum(test_counts.values())
    index_rows = []
    topic_rows = []
    short_names = {
        7: "Intl. Master",
        9: "Intl. GM",
        10: "LGM",
    }
    for tf, (tnum, title, rrange, topics) in zip(tier_files, TIER_META):
        bname = os.path.basename(tf)
        test_col = f"{test_counts[tnum]}" if test_counts[tnum] else "-"
        index_rows.append(
            f"| {tnum} | [**{title}**]({bname}) | {rrange} | `{bname}` | {counts[tnum]} | {test_col} |"
        )
        tlabel = short_names.get(tnum, title)
        topic_rows.append(f"| **{tnum}. {tlabel}** | {topics} |")

    index_table = "\n".join(index_rows)
    topic_table = "\n".join(topic_rows)

    return f"""# The Ultimate Competitive Programming Roadmap

```text
   ____ ____    ____                 _                 
  / ___|  _ \\  |  _ \\ ___  __ _  __| |_ __ ___   __ _ _ __  
 | |   | |_) | | |_) / _ \\/ _` |/ _` | '_ ` _ \\ / _` | '_ \\ 
 | |___|  __/  |  _ < (_) | (_| | (_| | | | | | | (_| | |_) |
  \\____|_|     |_| \\_\\___/ \\__,_|\\__,_|_| |_| |_|\\__,_| .__/ 
                                                      |_|    
```
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![Problems](https://img.shields.io/badge/Problems-{total}-orange.svg)]()

> A structured, progressive guide from **Newbie** to **Legendary Grandmaster**.
> Features **{total} curated practice problems** plus **{total_tests} blind checkpoint problems** (all verified with English statements and free access)
> cross-referenced from **Codeforces, CSES, AtCoder, LeetCode, USACO, SPOJ, GeeksforGeeks, Library Checker, and IOI/APIO**.

---

## How to Use This Roadmap

| Symbol | Meaning |
|--------|---------|
| **[P1]** | **Highest Priority**: Master this before moving on. |
| **[P2]** | **High Priority**: Core topic, do after P1. |
| **[P3]** | **Medium Priority**: Important, can be revisited. |
| **[P4]** | **Lower Priority**: Niche or supplementary. |
| ★ | **Core Pick**: Classic or high-value problem (do ★ first for a faster pass). |

- **No spoilers in Notes:** Notes mention the problem's general theme without giving away the trick.
- **Checkpoints (Tiers 1–6):** Each tier ends with a short self-check list and 5 untagged problems so you can see where to jump in or whether you're ready to skip ahead.

---

## Tier Index (Matching Codeforces Titles Exactly)

| Tier | Title | CF Rating Range | File | Practice | Checkpoint |
|------|-------|-----------------|------|----------|------------|
{index_table}
| | | | **Total** | **{total}** | **{total_tests}** |

> **Note on Tiers 6–10 (`2100+`):** Problems from Master onward go beyond what I can personally verify from my own level. My guess is that once you're around Master, regular contests and upsolving on your own help more than following a sheet, though I can't say for sure since I'm still far from that level. Links and formatting are still checked automatically across all 10 tiers.

---

## Topic Coverage by Tier

| Tier | Key Topics |
|------|------------|
{topic_table}

---

*Start from Tier 1 (Newbie) and work upward, or use the checkpoint tests at the bottom of Tiers 1–6 to find your starting spot.*

"""


def main() -> None:
    tier_files = sorted(glob.glob(os.path.join(ROOT_DIR, "tier_*.md")))
    counts: dict[int, int] = {}
    test_counts: dict[int, int] = {}
    for tf in tier_files:
        m = re.search(r"tier_(\d+)_", os.path.basename(tf))
        if not m:
            continue
        tnum = int(m.group(1))
        cnt, tcnt = count_tier_problems(tf)
        counts[tnum] = cnt
        test_counts[tnum] = tcnt
        sync_tier_total_line(tf, tnum, cnt)

    total = sum(counts.values())
    total_tests = sum(test_counts.values())
    sync_readme(total, total_tests)

    header = build_header(tier_files, counts, test_counts)
    out_path = os.path.join(ROOT_DIR, "ultimate_roadmap.md")
    with open(out_path, "w", encoding="utf-8") as outfile:
        outfile.write(header)
        for tf in tier_files:
            with open(tf, "r", encoding="utf-8") as f:
                outfile.write(f.read().rstrip() + "\n\n")

    print(
        f"Compiled {len(tier_files)} tier files ({total} practice + {total_tests} checkpoint test problems) into ultimate_roadmap.md"
    )


if __name__ == "__main__":
    main()

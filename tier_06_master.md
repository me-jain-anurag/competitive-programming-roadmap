# Tier 6: Master (CF Rating 2100 – 2299)

> **Goal**: Unify range data structures with advanced tree, DAG, and algebraic techniques. Master Lazy Segment Trees, Euler Tours & Small-to-Large merging, Re-rooting DP, SOS DP, SCCs & 2-SAT, Inclusion-Exclusion, Matrix Exponentiation, Centroid Decomposition, and Regret Greedy.

At this tier you combine range data structures with trees, condensation graphs, and algebraic counting. You learn lazy propagation for complex range updates, flattening trees via Euler tours and DSU-on-tree merging, two-pass re-rooting DP, Sum-over-Subsets (SOS) DP, Strongly Connected Components and 2-SAT, inclusion-exclusion, matrix exponentiation for recurrences and fixed-length walks, centroid decomposition, and heap-based regret greedy.

> **Skip / Placement Check:** Already hovering near Master (`2100+`)? Try the [Tier 6 Self-Audit & Checkpoint Test](#tier-6-self-audit--checkpoint-test) at the bottom to check where you stand.

> **Note (Tiers 6–10, `2100+`):** Problems from Master onward go beyond what I can personally evaluate from my current level (see the README disclaimer; links and formatting are still checked automatically). My guess is that around Master, regular contests and upsolving on your own start mattering more than following any sheet, though I can't say for sure since I'm far from that level myself.

---

## 6.1 Segment Tree with Lazy Propagation [P1]

**Topics**: Lazy tag composition (range add, range set + add, affine `b*x + c`, arithmetic progressions), bitwise lazy propagation, DP accelerated with lazy SegTree.

**Patterns**:
- Keep tag priority strict (e.g., assignment tags overwrite or flush additive tags before descending).
- Always push pending tags cleanly in `push()` before inspecting or recursing into children.

**Classical Questions**: Range add/set/affine updates, circular range queries, lazy-SegTree DP transitions.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Range Update Queries](https://cses.fi/problemset/task/1651) | CSES 1651 | Range increment + point query |
| 2 | [HORRIBLE - Horrible Queries](https://www.spoj.com/problems/HORRIBLE/) | SPOJ HORRIBLE | Range increment + range sum |
| 3 | [LITE - Light Switching](https://www.spoj.com/problems/LITE/) | SPOJ LITE | Range boolean toggle queries |
| 4 | ★ [Range Updates and Sums](https://cses.fi/problemset/task/1735) | CSES 1735 | Combined range set and add |
| 5 | ★ [Range Affine Range Sum](https://atcoder.jp/contests/practice2/tasks/practice2_k) | AtCoder ACL-K | Composite affine updates |
| 6 | [Polynomial Queries](https://cses.fi/problemset/task/1736) | CSES 1736 | Step-increasing range updates |
| 7 | [Circular RMQ](https://codeforces.com/problemset/problem/52/C) | CF 52C | Wrap-around range min/add |
| 8 | [XOR on Segment](https://codeforces.com/problemset/problem/242/E) | CF 242E | Range bitwise XOR + sum |
| 9 | [Range Module](https://leetcode.com/problems/range-module/) | LC 715 | Dynamic interval tracking |
| 10 | [Falling Squares](https://leetcode.com/problems/falling-squares/) | LC 699 | Large-coordinate max updates |
| 11 | ★ [Intervals](https://atcoder.jp/contests/dp/tasks/dp_w) | AtCoder DP-W | Range-update DP optimization |

---

## 6.2 Euler Tour & Subtree/Path Queries on Trees [P1]

**Topics**: Tree flattening (`[tin[v], tout[v]]`), subtree range queries, path aggregates via entry/exit events, Small-to-Large merging (`DSU on tree`).

**Patterns**:
- Subtrees map to contiguous intervals `[tin[v], tout[v]]`, converting subtree queries into standard 1D array queries.
- Small-to-Large always moves data from the smaller child into the larger child, bounding total work by `O(N log N)`.

**Classical Questions**: Dynamic subtree updates, path sum queries, subtree distinct colors and dominant values.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Subtree Queries](https://cses.fi/problemset/task/1137) | CSES 1137 | Point update + subtree sum |
| 2 | [Vertex Add Subtree Sum](https://judge.yosupo.jp/problem/vertex_add_subtree_sum) | Library Checker | Subtree query benchmark |
| 3 | ★ [Path Queries](https://cses.fi/problemset/task/1138) | CSES 1138 | Root-to-node dynamic sums |
| 4 | [Vertex Add Path Sum](https://judge.yosupo.jp/problem/vertex_add_path_sum) | Library Checker | Arbitrary path sum queries |
| 5 | [Number of Nodes in Sub-Tree With Same Label](https://leetcode.com/problems/number-of-nodes-in-the-sub-tree-with-the-same-label/) | LC 1519 | Subtree count merge warmup |
| 6 | [Propagating tree](https://codeforces.com/problemset/problem/383/C) | CF 383C | Parity-alternating subtree updates |
| 7 | [New Year Tree](https://codeforces.com/problemset/problem/620/E) | CF 620E | Subtree distinct-color counts |
| 8 | [Promotion Counting](https://usaco.org/index.php?page=viewproblem2&cpid=696) | USACO Platinum | Threshold counts per subtree |
| 9 | ★ [Distinct Colors](https://cses.fi/problemset/task/1139) | CSES 1139 | Subtree distinct color count |
| 10 | ★ [Lomsat gelral](https://codeforces.com/problemset/problem/600/E) | CF 600E | Dominating colors per subtree |

---

## 6.3 Re-rooting DP [P2]

**Topics**: Two-pass tree DP (bottom-up + top-down complement), prefix/suffix child combining when inverse operations don't exist.

**Patterns**:
- Compute subtree answers bottom-up first, then pass the outside-subtree state top-down from parent to children.
- Always use prefix/suffix child arrays instead of subtraction/division when the operator is non-invertible (max, zero-prone modulo).

**Classical Questions**: Distance/farthest sums from every vertex, modular subtree products, path equilibrium counts.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Sum of Distances in Tree](https://leetcode.com/problems/sum-of-distances-in-tree/) | LC 834 | All-roots distance sum |
| 2 | ★ [Tree Distances I](https://cses.fi/problemset/task/1132) | CSES 1132 | Farthest node per root |
| 3 | ★ [Tree Distances II](https://cses.fi/problemset/task/1133) | CSES 1133 | Large-N all-roots distance sum |
| 4 | [Directory Traversal](https://usaco.org/index.php?page=viewproblem2&cpid=814) | USACO Gold | Weighted relative path minimization |
| 5 | [Tree Painting](https://codeforces.com/problemset/problem/1187/E) | CF 1187E | Optimal starting root choice |
| 6 | ★ [Subtree](https://atcoder.jp/contests/dp/tasks/dp_v) | AtCoder DP-V | Non-invertible modulo re-rooting |
| 7 | [Count Subtrees With Max Distance](https://leetcode.com/problems/count-subtrees-with-max-distance-between-cities/) | LC 1617 | Subtree diameter distribution |
| 8 | [Minimum Edge Weight Equilibrium Queries](https://leetcode.com/problems/minimum-edge-weight-equilibrium-queries-in-a-tree/) | LC 2846 | Path weight histogram queries |

---

## 6.4 SOS DP (Sum over Subsets) [P2]

**Topics**: Zeta/Möbius transforms over bitmasks in `O(N · 2^N)`, subset vs superset DP, combining SOS with inclusion-exclusion or top-2 tracking.

**Patterns**:
- Iterate bit dimensions `0..B-1` sequentially so states update in `O(B · 2^B)` without overlapping subsets.
- Any disjoint-bit condition (`(x & y) == 0`) maps directly to submasks of the bitwise complement.

**Classical Questions**: Subset/superset counts, disjoint bitmask existence, top-2 supermask tracking.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [SOS Bit Problem](https://cses.fi/problemset/task/1654) | CSES 1654 | Submask & supermask basics |
| 2 | ★ [Compatible Numbers](https://codeforces.com/problemset/problem/165/E) | CF 165E | Pairwise zero-AND existence |
| 3 | [Jzzhu and Numbers](https://codeforces.com/problemset/problem/449/D) | CF 449D | Zero-AND subsequence counting |
| 4 | [And Subset Count](https://cses.fi/problemset/task/3141) | CSES 3141 | Exact bitwise-AND subset counts |
| 5 | ★ [Bits And Pieces](https://codeforces.com/problemset/problem/1208/F) | CF 1208F | Maximizing bitwise OR-AND triplet |
| 6 | [Vowels](https://codeforces.com/problemset/problem/383/E) | CF 383E | Subset mask query over alphabet |

---

## 6.5 SCCs, 2-SAT & Condensation Graph [P2]

**Topics**: Kosaraju / Tarjan SCCs, DAG condensation DP, boolean satisfiability via implication graphs (2-SAT).

**Patterns**:
- Encode every 2-SAT constraint `(a OR b)` symmetrically via contrapositives (`!a -> b`, `!b -> a`).
- Check satisfiability by ensuring no variable shares an SCC with its negation.

**Classical Questions**: SCC labeling, condensation max path, 2-SAT variable assignment, switch/chord modeling.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Strongly Connected Components (Yosupo)](https://judge.yosupo.jp/problem/scc) | Library Checker | Condensation order template |
| 2 | [SCC](https://atcoder.jp/contests/practice2/tasks/practice2_g) | AtCoder ACL-G | Topological SCC verification |
| 3 | ★ [Planets and Kingdoms](https://cses.fi/problemset/task/1683) | CSES 1683 | Component labeling |
| 4 | [Flight Routes Check](https://cses.fi/problemset/task/1682) | CSES 1682 | Mutual reachability verification |
| 5 | [Checkposts](https://codeforces.com/problemset/problem/427/C) | CF 427C | Component-wise min cost + ways |
| 6 | ★ [Coin Collector](https://cses.fi/problemset/task/1686) | CSES 1686 | Directed path reward maximization |
| 7 | [Two SAT](https://atcoder.jp/contests/practice2/tasks/practice2_h) | AtCoder ACL-H | Clean 2-SAT template |
| 8 | [2 Sat](https://judge.yosupo.jp/problem/two_sat) | Library Checker | Large-scale 2-SAT verification |
| 9 | ★ [Giant Pizza](https://cses.fi/problemset/task/1684) | CSES 1684 | Preference satisfaction 2-SAT |
| 10 | [The Door Problem](https://codeforces.com/problemset/problem/776/D) | CF 776D | Coupled toggle constraints |
| 11 | [Two Sets](https://codeforces.com/problemset/problem/468/B) | CF 468B | Paired sum partition feasibility |
| 12 | [Ring Road 2](https://codeforces.com/problemset/problem/27/D) | CF 27D | Non-intersecting circle chords |

---

## 6.6 Inclusion-Exclusion Principle [P3]

**Topics**: Alternating-sign union counting, Möbius function / prime-subset sieve, bounded Stars & Bars, obstacle-avoidance grid counting.

**Patterns**:
- Combine Stars & Bars with `2^K` subset inclusion-exclusion whenever `K <= 20` items have upper bounds.
- Use Möbius inversion or divisor counts to turn `gcd == 1` conditions into clean divisor multiples.

**Classical Questions**: Coprime pairs/subsequences, bounded distributions, obstacle paths.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Indivisibility](https://codeforces.com/problemset/problem/630/K) | CF 630K | Small prime exclusion |
| 2 | [Ugly Number III](https://leetcode.com/problems/ugly-number-iii/) | LC 1201 | Divisibility count + search |
| 3 | ★ [Prime Multiples](https://cses.fi/problemset/task/2185) | CSES 2185 | Subset union cardinality |
| 4 | ★ [Counting Coprime Pairs](https://cses.fi/problemset/task/2417) | CSES 2417 | Pairwise coprime count |
| 5 | [Coprime Subsequences](https://codeforces.com/problemset/problem/803/F) | CF 803F | Global GCD equal to 1 subsets |
| 6 | [Unusual Sequences](https://codeforces.com/problemset/problem/900/D) | CF 900D | Sequence count with exact GCD |
| 7 | [Mike and Foam](https://codeforces.com/problemset/problem/547/C) | CF 547C | Dynamic coprime pair queries |
| 8 | ★ [Devu and Flowers](https://codeforces.com/problemset/problem/451/E) | CF 451E | Upper-bounded group distributions |
| 9 | [Grid 2](https://atcoder.jp/contests/dp/tasks/dp_y) | AtCoder DP-Y | Large grid with obstacles |

---

## 6.7 Matrix Exponentiation [P3]

**Topics**: `K x K` recurrence matrices in `O(K^3 log N)`, fixed-length graph walks, min-plus semiring walks, modular exponent reduction.

**Patterns**:
- Model linear recurrences or transition-matrix walks over huge `N <= 10^18` by binary exponentiation.
- Replacing `(+, *)` with `(min, +)` finds minimum-cost walks of exact length `K` in `O(N^3 log K)`.

**Classical Questions**: Large-N recurrences, K-edge path counts and shortest walks, compound recurrences.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [N-th Tribonacci Number](https://leetcode.com/problems/n-th-tribonacci-number/) | LC 1137 | Small-order recurrence warmup |
| 2 | [Knight Dialer](https://leetcode.com/problems/knight-dialer/) | LC 935 | Fixed-state transition matrix |
| 3 | [Fibonacci Numbers](https://cses.fi/problemset/task/1722) | CSES 1722 | `N <= 10^18` Fibonacci |
| 4 | [Throwing Dice](https://cses.fi/problemset/task/1096) | CSES 1096 | Bounded-step recurrence |
| 5 | ★ [Graph Paths I](https://cses.fi/problemset/task/1723) | CSES 1723 | Exact K-edge walk count |
| 6 | ★ [Graph Paths II](https://cses.fi/problemset/task/1724) | CSES 1724 | Minimum-weight K-edge walk |
| 7 | [Walk](https://atcoder.jp/contests/dp/tasks/dp_r) | AtCoder DP-R | Total K-edge directed paths |
| 8 | [Xor-sequences](https://codeforces.com/problemset/problem/691/E) | CF 691E | Bitwise popcount transition graph |
| 9 | [Magic Gems](https://codeforces.com/problemset/problem/1117/D) | CF 1117D | High-order linear recurrence |
| 10 | [Product Oriented Recurrence](https://codeforces.com/problemset/problem/1182/E) | CF 1182E | Multiplicative recurrence term |

---

## 6.8 Centroid Decomposition [P3]

**Topics**: Recursive `<= N/2` balanced tree decomposition, centroid-tree height `O(log N)`, distance-count and dynamic nearest-marked queries.

**Patterns**:
- Every path passes through a unique lowest common ancestor in the centroid hierarchy, giving `O(log N)` update/query paths.

**Classical Questions**: Finding centroids, exact-distance path counts, nearest marked node queries.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Finding a Centroid](https://cses.fi/problemset/task/2079) | CSES 2079 | Subtree-size balanced vertex |
| 2 | ★ [Fixed-Length Paths I](https://cses.fi/problemset/task/2080) | CSES 2080 | Count exact-length tree paths |
| 3 | [Fixed-Length Paths II](https://cses.fi/problemset/task/2081) | CSES 2081 | Range-bounded path lengths |
| 4 | [Ciel the Commander](https://codeforces.com/problemset/problem/321/C) | CF 321C | Tree depth-bounded labeling |
| 5 | ★ [Xenia and Tree](https://codeforces.com/problemset/problem/342/E) | CF 342E | Dynamic nearest marked distance |
| 6 | [Race](https://oj.uz/problem/view/IOI11_race) | oj.uz IOI 2011 | Minimum edges for target length |
| 7 | [QTREE5](https://www.spoj.com/problems/QTREE5/) | SPOJ QTREE5 | Dynamic toggle nearest query |

---

## 6.9 Advanced Greedy & Observation [P4]

**Topics**: Exchange arguments, priority-queue regret greedy, multi-machine interval scheduling, Master-tier structural sequence transformations.

**Patterns**:
- When processing prefixes sequentially with a budget, push taken benefits/costs into a heap so you can "regret" (undo/swap) suboptimal earlier choices cleanly!

**Classical Questions**: Refueling stops, K-resource interval scheduling, periodic budget regret, array transformation bounds.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [IPO](https://leetcode.com/problems/ipo/) | LC 502 | Capital-gated profit selection |
| 2 | [Minimum Number of Refueling Stops](https://leetcode.com/problems/minimum-number-of-refueling-stops/) | LC 871 | Prefix reachability stop choice |
| 3 | [Course Schedule III](https://leetcode.com/problems/course-schedule-iii/) | LC 630 | Deadline-constrained selection |
| 4 | ★ [Movie Festival II](https://cses.fi/problemset/task/1632) | CSES 1632 | Multi-slot interval scheduling |
| 5 | [Projects](https://cses.fi/problemset/task/1140) | CSES 1140 | Weighted interval selection |
| 6 | [Pairs of Segments](https://codeforces.com/problemset/problem/1841/D) | CF 1841D | Disjoint pair formation |
| 7 | ★ [Money Buys Less Happiness Now](https://codeforces.com/problemset/problem/1974/G) | CF 1974G | Periodic income maximization |
| 8 | [Feed Cats](https://codeforces.com/problemset/problem/1932/F) | CF 1932F | Interval conflict selection |
| 9 | [Set To Max (Hard Version)](https://codeforces.com/problemset/problem/1904/D2) | CF 1904D2 | Range assignment reachability |

---

### Tier 6 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | Lazy Segment Tree, Euler Tour & Small-to-Large |
| [P2] | Re-rooting DP, SOS DP, SCCs & 2-SAT |
| [P3] | Inclusion-Exclusion, Matrix Exponentiation, Centroid Decomposition |
| [P4] | Advanced Greedy & Observation |

**Total problems in Tier 6: 82**

---

## Tier 6 Self-Audit & Checkpoint Test

### Part A: Quick Section Self-Audit
Check each box if you can design and implement it cleanly without hints:
- [ ] **6.1** Implement lazy SegTrees cleanly including multiple non-commutative tags
- [ ] **6.2** Flatten trees for subtree/path queries and deploy DSU-on-tree merging
- [ ] **6.3** Compute all-roots answers cleanly with prefix/suffix child combining
- [ ] **6.4** Write SOS DP over submasks/supermasks in `O(B · 2^B)`
- [ ] **6.5** Build condensation DAGs and model constraints into 2-SAT implication graphs
- [ ] **6.6** Combine Stars & Bars or GCD invariants with Inclusion-Exclusion
- [ ] **6.7** Convert recurrences and min-plus K-step walks to matrix powers
- [ ] **6.8** Build centroid decompositions and query `O(log N)` ancestor distances
- [ ] **6.9** Apply heap-based regret greedy on sequential budget problems

> **Note:** At `2100+`, my guess is that live contests and upsolving your own mistakes probably do more for your rating than grinding sheets, though take that with a grain of salt since I'm still far below Master myself.

### Part B: Blind Checkpoint Test (Timed Mini-Contest)
Try these **5 unseen, untagged** problems on your own in **~180–240 minutes** before looking at the notes below:

| Test # | Problem | Source | Suggested Time |
|--------|---------|--------|----------------|
| 1 | [Blocking Elements](https://codeforces.com/problemset/problem/1918/D) | CF 1918D | 30 min |
| 2 | [The BOSS Can Count Pairs](https://codeforces.com/problemset/problem/1830/B) | CF 1830B | 35 min |
| 3 | [Promising String (hard version)](https://codeforces.com/problemset/problem/1660/F2) | CF 1660F2 | 40 min |
| 4 | [Timofey and Black-White Tree](https://codeforces.com/problemset/problem/1790/F) | CF 1790F | 45 min |
| 5 | [Vlad and the Nice Paths (hard version)](https://codeforces.com/problemset/problem/1811/G2) | CF 1811G2 | 50 min |

<details>
<summary>How to read your score &amp; where to jump in (open after trying)</summary>

- **3–5 / 5 solo AC within ~240 min:** Tier 6 is solid. Focus mainly on live/virtual Div.1/ARC contests and upsolving (treat Tiers 7–10 as a topic index when needed).
- **1–2 / 5 solo AC:** Focus on the mapped sections below.
- **0 / 5 solo AC:** Start from **Section 6.1** (or strengthen Tier 5 DS + DP first).

| Test # | Primary Sections Tested |
|--------|-------------------------|
| 1 | `6.1` / `5.9` Binary Search + Monotone Queue / SegTree DP |
| 2 | `6.9` / `6.6` Value-Bounded Observation & Pair Counting |
| 3 | `6.1` / `5.2` Modular Prefix Balance + Dynamic Queries |
| 4 | `6.8` Centroid / Bounded-Distance Tree Updates |
| 5 | `6.6` / `6.1` Sequence Combinatorics DP |

</details>

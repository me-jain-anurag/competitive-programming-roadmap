# Tier 3: Specialist (CF Rating 1400 – 1599)

> **Goal**: Transition from "knowing how to code" to "identifying what structure governs a problem." Master binary search on answer, sorting & interval sweeps, DFS/BFS & permutation cycle decomposition, intro DP, DSU, counting/combinatorics, and constructive observations.

At this tier you build the core algorithmic toolkit needed to reach and hold Specialist (and solve Div.2 C / Div.3 D–E / AtCoder ABC C–D / early ICPC problems reliably). You internalize parametric binary search, graph and tree traversals, permutation cycle decomposition, foundational 1D/2D DP, intermediate greedy invariants, combinatorics & contribution counting, Disjoint Set Union, and Meet-in-the-Middle.

> **Skip / Placement Check:** Already consistently solving Div.2 C problems? Take the [Tier 3 Self-Audit & Checkpoint Test](#tier-3-self-audit--checkpoint-test) at the bottom to test yourself cold before committing to sections.

---

## 3.1 Binary Search on Answer & Parametric Search [P1]

**Topics**: Binary searching on solution values instead of array indices, monotonic feasibility checks (`check(mid)`), continuous/precision binary search, multi-constraint scheduling checks.

**Patterns**:
- Whenever constraints show an optimization objective ("minimize the maximum..." or "maximize the minimum...") with a monotonic cutoff, replace optimization with decision `canAchieve(X)`.
- Validate integer bounds carefully to avoid infinite loops and overflow inside `check(mid)`.

**Classical Questions**: Machine scheduling, array partition bounds, spacing maximization, monotonic matrix counting.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | LC 875 | Monotonic rate feasibility warmup |
| 2 | ★ [Capacity to Ship Packages](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | LC 1011 | Ordered capacity partitioning |
| 3 | ★ [Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | LC 410 | Contiguous partition bound |
| 4 | ★ [Factory Machines](https://cses.fi/problemset/task/1620) | CSES 1620 | Overflow-sensitive production bound |
| 5 | ★ [Array Division](https://cses.fi/problemset/task/1085) | CSES 1085 | Balanced subarray limit |
| 6 | ★ [Multiplication Table](https://cses.fi/problemset/task/2422) | CSES 2422 | K-th order value in structured table |
| 7 | [Buy an Integer](https://atcoder.jp/contests/abc146/tasks/abc146_c) | AtCoder ABC146-C | Digit-dependent monotonic formula |
| 8 | [Poisoned Dagger](https://codeforces.com/problemset/problem/1613/C) | CF 1613C | Interval union coverage threshold |
| 9 | ★ [Aggressive Cows](https://www.spoj.com/problems/AGGRCOW/) | SPOJ AGGRCOW | Spacing maximization classic |
| 10 | [EKO - Eko](https://www.spoj.com/problems/EKO/) | SPOJ EKO | Cutoff height bound |
| 11 | [Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | LC 1482 | Time threshold with adjacency rules |
| 12 | [Magic Powder - 1](https://codeforces.com/problemset/problem/670/D1) | CF 670D1 | Multi-ingredient budget check |
| 13 | [Maximum Median](https://codeforces.com/problemset/problem/1201/C) | CF 1201C | Order-statistic maximization |
| 14 | [Burning Midnight Oil](https://codeforces.com/problemset/problem/165/B) | CF 165B | Decaying geometric series threshold |
| 15 | ★ [Schedule Management](https://codeforces.com/problemset/problem/1701/C) | CF 1701C | Worker-task completion bound |
| 16 | [Jumping Through Segments](https://codeforces.com/problemset/problem/1907/D) | CF 1907D | Reachable interval tracking per step |
| 17 | [Social Distancing](https://usaco.org/index.php?page=viewproblem2&cpid=1038) | USACO Silver | Disjoint-interval placement bound |
| 18 | [Find Peak Element](https://leetcode.com/problems/find-peak-element/) | LC 162 | Local slope bisection |
| 19 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | LC 4 | Dual-array partition search |

---

## 3.2 Sorting Algorithms, Intervals & Custom Comparators [P1]

**Topics**: Merge sort / inversion counting, custom weak-ordering comparators, coordinate/event sweeping, interval merging and scheduling.

**Patterns**:
- Sorting by start time vs. end time changes what invariants hold while sweeping left-to-right.
- Every custom comparator in C++ must implement strict weak ordering (`comp(x, x)` must be `false`).
- Frequency weights sorted alongside elements expose optimal alignment quickly.

**Classical Questions**: Counting inversions, merging/allocating intervals, multi-key sorting, 2D frequency weighting.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Sort an Array](https://leetcode.com/problems/sort-an-array/) | LC 912 | Divide-and-conquer sorting |
| 2 | [Queue at the School](https://codeforces.com/problemset/problem/266/B) | CF 266B | Small-scale swap simulation |
| 3 | [Min Difference](https://atcoder.jp/contests/abc212/tasks/abc212_c) | AtCoder ABC212-C | Nearest-element scan across arrays |
| 4 | ★ [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | LC 56 | Canonical interval consolidation |
| 5 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | LC 435 | Conflict minimization |
| 6 | [Largest Number](https://leetcode.com/problems/largest-number/) | LC 179 | Custom string concatenation order |
| 7 | ★ [Restaurant Customers](https://cses.fi/problemset/task/1619) | CSES 1619 | Concurrency peak via event sweep |
| 8 | ★ [Room Allocation](https://cses.fi/problemset/task/1164) | CSES 1164 | Resource reuse assignment |
| 9 | [Tasks and Deadlines](https://cses.fi/problemset/task/1630) | CSES 1630 | Latency minimization ordering |
| 10 | ★ [Inversion Count](https://www.spoj.com/problems/INVCNT/) | SPOJ INVCNT | Exact array inversion counting |
| 11 | [Lifeguards (Silver)](https://usaco.org/index.php?page=viewproblem2&cpid=786) | USACO Silver | Unique coverage calculation via events |
| 12 | [Arranging The Sheep](https://codeforces.com/problemset/problem/1520/E) | CF 1520E | Contiguous cluster alignment |
| 13 | [Photoshoot for Gorillas](https://codeforces.com/problemset/problem/2000/E) | CF 2000E | 2D subgrid coverage weighting |
| 14 | ★ [Greetings](https://codeforces.com/problemset/problem/1915/F) | CF 1915F | Pairwise segment containment |

---

## 3.3 Graph DFS, Flood Fill & Permutation Cycles [P1]

**Topics**: Adjacency lists, grid flood fill, connected components, unicyclic graphs, and **permutation cycle decomposition** (functional graphs where every node has out-degree 1).

**Patterns**:
- Grid cells form an implicit 4-neighbor or 8-neighbor graph.
- Whenever a problem gives a permutation `p[1..n]` with swaps or repeated transitions `i -> p[i]`, model it as **disjoint directed cycles** immediately: components never interfere, and cycles carry clean size/swap invariants!

**Classical Questions**: Flood fill, connected components, functional graph cycles, permutation swap costs, cycle lengths.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | LC 1971 | Reachability traversal warmup |
| 2 | [Flood Fill](https://leetcode.com/problems/flood-fill/) | LC 733 | Grid region coloring |
| 3 | ★ [Number of Islands](https://leetcode.com/problems/number-of-islands/) | LC 200 | Grid connected components |
| 4 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | LC 695 | Largest component tracking |
| 5 | [Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/) | LC 1020 | Boundary-anchored grid DFS |
| 6 | ★ [Counting Rooms](https://cses.fi/problemset/task/1192) | CSES 1192 | Large grid component count |
| 7 | ★ [Building Roads](https://cses.fi/problemset/task/1666) | CSES 1666 | Connecting components cleanly |
| 8 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | LC 133 | Node-mapped graph copy |
| 9 | [Unicyclic Components](https://atcoder.jp/contests/abc292/tasks/abc292_d) | AtCoder ABC292-D | Vertex vs edge counts per component |
| 10 | [The Bovine Shuffle](https://usaco.org/index.php?page=viewproblem2&cpid=764) | USACO Silver | Permanent positions in functional graph |
| 11 | ★ [Books Exchange (hard version)](https://codeforces.com/problemset/problem/1249/B2) | CF 1249B2 | Permutation return times |
| 12 | [Disappearing Permutation](https://codeforces.com/problemset/problem/2086/C) | CF 2086C | Incremental cycle queries |
| 13 | [Permutation Game](https://codeforces.com/problemset/problem/1968/D) | CF 1968D | Optimal stopping along a cycle |
| 14 | ★ [Sakurako, Kosuke, and the Permutation](https://codeforces.com/problemset/problem/2033/E) | CF 2033E | Swap minimization across cycles |
| 15 | ★ [Planets Cycles](https://cses.fi/problemset/task/1751) | CSES 1751 | Cycle + tail steps in functional graph |
| 16 | [Permutation Rounds](https://cses.fi/problemset/task/3398) | CSES 3398 | Global permutation cycle order |
| 17 | [Swap Round Sorting](https://cses.fi/problemset/task/1698) | CSES 1698 | Decomposing swaps into parallel rounds |

---

## 3.4 Tree Traversal & Properties [P1]

**Topics**: Rooted tree recursion without `visited[]` arrays (passing `parent`), bottom-up subtree aggregation, Euler walk order, tree diameter.

**Patterns**:
- Trees have `N - 1` edges and no cycles, so passing `parent` prevents revisiting ancestors.
- Subtree statistics combine bottom-up in post-order traversal in `O(N)`.

**Classical Questions**: Subtree sizes, tree diameter, root-to-leaf constraints, lexicographical tree tours.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | LC 104 | Binary tree height recursion |
| 2 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | LC 543 | Subtree path-length recursion |
| 3 | [Lowest Common Ancestor](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | LC 236 | Binary tree common ancestor |
| 4 | ★ [Subordinates](https://cses.fi/problemset/task/1674) | CSES 1674 | Subtree size computation |
| 5 | ★ [Takahashi Tour](https://atcoder.jp/contests/abc213/tasks/abc213_d) | AtCoder ABC213-D | Lexicographically ordered tree walk |
| 6 | [White-Black Balanced Subtrees](https://codeforces.com/problemset/problem/1676/G) | CF 1676G | Subtree count equilibrium |
| 7 | [Anji's Binary Tree](https://codeforces.com/problemset/problem/1900/C) | CF 1900C | Top-down operation minimization |
| 8 | [Longest path in a tree](https://www.spoj.com/problems/PT07Z/) | SPOJ PT07Z | Unweighted tree diameter |
| 9 | ★ [Tree Diameter](https://cses.fi/problemset/task/1131) | CSES 1131 | General unrooted tree diameter |
| 10 | [Queen](https://codeforces.com/problemset/problem/1143/C) | CF 1143C | Local parent-child filtering |
| 11 | ★ [Kefa and Park](https://codeforces.com/problemset/problem/580/C) | CF 580C | Constrained root-to-leaf reachability |
| 12 | [Time Needed to Inform All Employees](https://leetcode.com/problems/time-needed-to-inform-all-employees/) | LC 1376 | Weighted broadcast depth |

---

## 3.5 Intermediate Graph Traversal: BFS & Applications [P1]

**Topics**: Queue-based unweighted shortest paths, path reconstruction, multi-source BFS, bipartite 2-coloring, cycle extraction, implicit state-space BFS.

**Patterns**:
- Model non-grid transitions (e.g. number operations or time-indexed safety) as shortest paths on an implicit graph.
- Track `parent[]` on discovery to reconstruct exact paths cleanly.

**Classical Questions**: Grid maze escape, multi-source propagation, bipartite graph validation, state transformation BFS.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | LC 1091 | 8-directional grid BFS |
| 2 | ★ [Labyrinth](https://cses.fi/problemset/task/1193) | CSES 1193 | Shortest path reconstruction |
| 3 | [Message Route](https://cses.fi/problemset/task/1667) | CSES 1667 | Graph shortest path recovery |
| 4 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | LC 994 | Simultaneous propagation BFS |
| 5 | [01 Matrix](https://leetcode.com/problems/01-matrix/) | LC 542 | Distance to nearest source |
| 6 | ★ [Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/) | LC 785 | 2-coloring conflict detection |
| 7 | [Building Teams](https://cses.fi/problemset/task/1668) | CSES 1668 | Graph bipartition assignment |
| 8 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | LC 207 | Dependency cycle detection |
| 9 | ★ [Round Trip](https://cses.fi/problemset/task/1669) | CSES 1669 | Undirected cycle recovery |
| 10 | ★ [Two Buttons](https://codeforces.com/problemset/problem/520/B) | CF 520B | Arithmetic state transformation |
| 11 | [Getting Zero](https://codeforces.com/problemset/problem/1661/B) | CF 1661B | Modular operation shortest path |
| 12 | [Multiply and Rotate](https://atcoder.jp/contests/abc235/tasks/abc235_d) | AtCoder ABC235-D | Digit-rotation state BFS |
| 13 | ★ [Monsters](https://cses.fi/problemset/task/1194) | CSES 1194 | Adversarial grid escape BFS |
| 14 | [Graph Girth](https://cses.fi/problemset/task/1707) | CSES 1707 | Shortest cycle length search |

---

## 3.6 Intro to Dynamic Programming [P1]

**Topics**: State design, memoization vs tabulation, coin change variants (ordered vs unordered combinations), divisor/step/block sequence DP.

**Patterns**:
- Write down the exact recurrence meaning in English before picking loop order.
- Watch loop nesting order carefully when counting distinct combinations vs ordered permutations.

**Classical Questions**: Step optimization, coin problems, divisor-jump DP, block deletion DP, two-turn state DP.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Min Cost Climbing Stairs](https://leetcode.com/problems/min-cost-climbing-stairs/) | LC 746 | Minimal 1D transition warmup |
| 2 | ★ [Frog 1](https://atcoder.jp/contests/dp/tasks/dp_a) | AtCoder DP-A | Classic 2-choice cost DP |
| 3 | ★ [Frog 2](https://atcoder.jp/contests/dp/tasks/dp_b) | AtCoder DP-B | Fixed-window transition DP |
| 4 | [Vacation](https://atcoder.jp/contests/dp/tasks/dp_c) | AtCoder DP-C | State-constrained daily choice |
| 5 | [House Robber](https://leetcode.com/problems/house-robber/) | LC 198 | Non-adjacent selection |
| 6 | [Cut Ribbon](https://codeforces.com/problemset/problem/189/A) | CF 189A | Exact target piece maximization |
| 7 | [Boredom](https://codeforces.com/problemset/problem/455/A) | CF 455A | Value-domain conflict DP |
| 8 | [Removing Digits](https://cses.fi/problemset/task/1637) | CSES 1637 | Digit-based state reduction |
| 9 | ★ [Dice Combinations](https://cses.fi/problemset/task/1633) | CSES 1633 | Ordered outcome counting |
| 10 | ★ [Minimizing Coins](https://cses.fi/problemset/task/1634) | CSES 1634 | Minimum coin count |
| 11 | ★ [Coin Combinations I](https://cses.fi/problemset/task/1635) | CSES 1635 | Ordered sum combinations |
| 12 | ★ [Coin Combinations II](https://cses.fi/problemset/task/1636) | CSES 1636 | Unordered sum combinations |
| 13 | [Orac and Models](https://codeforces.com/problemset/problem/1350/B) | CF 1350B | Divisibility chain subsequence |
| 14 | ★ [Block Sequence](https://codeforces.com/problemset/problem/1881/E) | CF 1881E | Sequence segmentation cost |
| 15 | [Mortal Kombat Tower](https://codeforces.com/problemset/problem/1418/C) | CF 1418C | Alternating-turn step limit DP |

---

## 3.7 Greedy Algorithms, Heaps & Invariants [P2]

**Topics**: Exchange arguments, priority-queue greedy balancing, local permutation updates, lexicographical string greedy, binary deficit greedy.

**Patterns**:
- Prove any greedy choice by checking what happens when two out-of-order steps are swapped.
- Track local invariants (broken adjacent orderings, max-heap frequencies) to avoid rebuilding structures from scratch.

**Classical Questions**: Interval scheduling, median L1 cost, Huffman merging, heap balancing, dynamic inversion updates.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Job Sequencing Problem](https://www.geeksforgeeks.org/problems/job-sequencing-problem-1587115620/1) | GFG | Deadline slot scheduling |
| 2 | ★ [Movie Festival](https://cses.fi/problemset/task/1629) | CSES 1629 | Classic interval scheduling |
| 3 | ★ [Stick Lengths](https://cses.fi/problemset/task/1074) | CSES 1074 | Equalizing element costs |
| 4 | [Reading Books](https://cses.fi/problemset/task/1631) | CSES 1631 | Bottleneck overlap bound |
| 5 | [Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | LC 881 | Weight-capped sorting match |
| 6 | [Jump Game](https://leetcode.com/problems/jump-game/) | LC 55 | Reachability boundary tracking |
| 7 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | LC 45 | Minimum greedy jumps |
| 8 | [Gas Station](https://leetcode.com/problems/gas-station/) | LC 134 | Circular route feasibility |
| 9 | [Candy](https://leetcode.com/problems/candy/) | LC 135 | Two-direction constraint pass |
| 10 | ★ [Stick Divisions](https://cses.fi/problemset/task/1161) | CSES 1161 | Cost-optimal merging |
| 11 | [Epic Transformation](https://codeforces.com/problemset/problem/1506/D) | CF 1506D | Distinct-element elimination |
| 12 | [Anna and the Valentine's Day Gift](https://codeforces.com/problemset/problem/1931/E) | CF 1931E | Digit-length competitive greedy |
| 13 | [Powered Addition](https://codeforces.com/problemset/problem/1338/A) | CF 1338A | Step-power non-decreasing fix |
| 14 | ★ [Collecting Numbers II](https://cses.fi/problemset/task/2217) | CSES 2217 | Dynamic swap inversion updates |

---

## 3.8 2D DP & Sequence DP [P2]

**Topics**: Grid path DP, prefix-sum-accelerated DP, LCS, edit distance, bounded value-transition DP, area cutting.

**Patterns**:
- When transitions sum over a prefix/range of states in the previous row, maintain prefix sums to drop an `O(V)` loop to `O(1)`.
- Use small base dimensions (`2` states or `[i][j]` substrings) cleanly without unnecessary dimensions.

**Classical Questions**: Grid path counts, bounded array fills, edit distance, LCS reconstruction, rectangle splitting.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | LC 62 | Unconstrained grid paths |
| 2 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | LC 64 | Weighted grid cost DP |
| 3 | ★ [Grid Paths I](https://cses.fi/problemset/task/1638) | CSES 1638 | Blocked grid path counting |
| 4 | [Grid 1](https://atcoder.jp/contests/dp/tasks/dp_h) | AtCoder DP-H | Large grid path modulo DP |
| 5 | [Between Two Arrays](https://atcoder.jp/contests/abc222/tasks/abc222_d) | AtCoder ABC222-D | Range-bounded sequence count |
| 6 | ★ [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | LC 1143 | Dual-sequence matching |
| 7 | [LCS](https://atcoder.jp/contests/dp/tasks/dp_f) | AtCoder DP-F | Optimal sequence reconstruction |
| 8 | ★ [Edit Distance](https://cses.fi/problemset/task/1639) | CSES 1639 | Classic string transformation distance |
| 9 | ★ [Array Description](https://cses.fi/problemset/task/1746) | CSES 1746 | Bounded adjacent transitions |
| 10 | [Counting Towers](https://cses.fi/problemset/task/2413) | CSES 2413 | Row-state configuration DP |
| 11 | [Maximal Square](https://leetcode.com/problems/maximal-square/) | LC 221 | Geometric grid DP |
| 12 | [Distinct Subsequences](https://leetcode.com/problems/distinct-subsequences/) | LC 115 | Subsequence matching count |
| 13 | ★ [Rectangle Cutting](https://cses.fi/problemset/task/1744) | CSES 1744 | Two-dimensional partition DP |

---

## 3.9 Combinatorics & Contribution Counting [P2]

**Topics**: Fundamental counting principles, factorials mod `10^9+7`, complementary counting, **linearity / contribution per element**, coordinate-decoupled counting.

**Patterns**:
- Frequently easier than summing over subarrays/pairs: calculate how many valid structures contain a single element `a[i]` (or pair property) directly!
- When multiple coordinates or conditions interact (like Manhattan distances), check if `X` and `Y` contribute independently.

**Classical Questions**: String/cycle permutations, triple exclusions, 2D Manhattan pair sums, bipartite exclusion counts.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Bit Strings](https://cses.fi/problemset/task/1617) | CSES 1617 | Modular counting warmup |
| 2 | ★ [K-th Beautiful String](https://codeforces.com/problemset/problem/1328/B) | CF 1328B | Combinatorial position lookup |
| 3 | [Two Round Dances](https://codeforces.com/problemset/problem/1433/E) | CF 1433E | Cyclic group arrangement count |
| 4 | [Make it Alternating](https://codeforces.com/problemset/problem/1879/C) | CF 1879C | Block deletion counting |
| 5 | [Distinct Trio](https://atcoder.jp/contests/abc252/tasks/abc252_d) | AtCoder ABC252-D | Triplet uniqueness count |
| 6 | ★ [Ball in Berland](https://codeforces.com/problemset/problem/1475/C) | CF 1475C | Degree-based pair counting |
| 7 | [AND Sequences](https://codeforces.com/problemset/problem/1513/B) | CF 1513B | Bitwise prefix-suffix constraint |
| 8 | ★ [Weird Sum](https://codeforces.com/problemset/problem/1648/A) | CF 1648A | Coordinate distance contribution |
| 9 | [Beautiful Triple Pairs](https://codeforces.com/problemset/problem/1974/C) | CF 1974C | Inclusion-based triple similarity |
| 10 | [Cyclic Permutations ](https://codeforces.com/problemset/problem/1391/C) | CF 1391C | Unimodal exclusion counting |
| 11 | [Sakurako's Box](https://codeforces.com/problemset/problem/2008/F) | CF 2008F | Pairwise product expectation |

---

## 3.10 Union-Find (DSU) [P3]

**Topics**: Disjoint Set Union with path compression & union by size/rank, dynamic component size/count, offline reversed deletions, cycle edge tracking.

**Patterns**:
- Maintain `size[]` or extra per-root aggregates alongside parent pointers for `O(α(N))` merges.
- When a problem removes edges over time, reverse the timeline so deletions become clean DSU unions!

**Classical Questions**: Component merging, cycle detection, sorted offline queries, reverse-time deletion queries.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Disjoint Set Union](https://atcoder.jp/contests/practice2/tasks/practice2_a) | AtCoder ACL-A | DSU verification template |
| 2 | ★ [Road Construction](https://cses.fi/problemset/task/1676) | CSES 1676 | Incremental component stats |
| 3 | [Network Breakdown](https://cses.fi/problemset/task/1677) | CSES 1677 | Offline edge disconnection |
| 4 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | LC 547 | Adjacency matrix components |
| 5 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) | LC 684 | Detecting redundant edge |
| 6 | [Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) | LC 990 | Equivalence constraint checking |
| 7 | ★ [News Distribution](https://codeforces.com/problemset/problem/1167/C) | CF 1167C | Group component sizes |
| 8 | [New Friends](https://atcoder.jp/contests/abc350/tasks/abc350_d) | AtCoder ABC350-D | Transitive closure capacity |
| 9 | ★ [Where is the Pizza?](https://codeforces.com/problemset/problem/1670/C) | CF 1670C | Cycle freedom choice count |
| 10 | [Wormhole Sort](https://usaco.org/index.php?page=viewproblem2&cpid=992) | USACO Silver | Threshold connectivity check |
| 11 | [MooTube](https://usaco.org/index.php?page=viewproblem2&cpid=788) | USACO Silver | Descending threshold queries |
| 12 | ★ [Destroying Array](https://codeforces.com/problemset/problem/722/C) | CF 722C | Dynamic contiguous segment weights |

---

## 3.11 Constructive, Bitwise & Structural Observations [P3]

**Topics**: Deriving structure from small cases (`N = 1..5`), parity/modulo/XOR constructions, periodic patterns, array growth & order invariants.

**Patterns**:
- Resist coding immediately on constructive/ad-hoc problems: test `N = 2, 3, 4` on paper to spot necessary conditions before assuming a construction.
- Always check extremes (minimum element, maximum value, ratio steps, parity invariance).

**Classical Questions**: Periodic constructions, ratio comparisons, XOR equality splitting, game divisibility invariants.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Frog Jumps](https://codeforces.com/problemset/problem/1324/C) | CF 1324C | Minimal step length bound |
| 2 | [XXXXX](https://codeforces.com/problemset/problem/1364/A) | CF 1364A | Modular non-divisible subarray |
| 3 | [Make It Beautiful](https://codeforces.com/problemset/problem/2118/C) | CF 2118C | Greedy bitwise construction |
| 4 | [Max Tree](https://codeforces.com/problemset/problem/2143/C) | CF 2143C | Directional edge assignment |
| 5 | [Not Assigning](https://codeforces.com/problemset/problem/1627/C) | CF 1627C | Prime-sum tree weighting |
| 6 | [Gray Code](https://cses.fi/problemset/task/2205) | CSES 2205 | Single-bit adjacent construction |
| 7 | [Inverse Inversions](https://cses.fi/problemset/task/2214) | CSES 2214 | Permutation construction by count |
| 8 | ★ [Towers](https://cses.fi/problemset/task/1073) | CSES 1073 | Dynamic sorted stack minimum |
| 9 | ★ [Raab Game I](https://cses.fi/problemset/task/3399) | CSES 3399 | Exact score permutation design |
| 10 | [Phoenix and Beauty](https://codeforces.com/problemset/problem/1348/B) | CF 1348B | Fixed-sum window construction |
| 11 | ★ [2^Sort](https://codeforces.com/problemset/problem/1692/G) | CF 1692G | Exponential ratio subarray count |
| 12 | [Rotation Matching](https://codeforces.com/problemset/problem/1365/C) | CF 1365C | Cyclic offset alignment |
| 13 | [Array Game](https://codeforces.com/problemset/problem/1904/C) | CF 1904C | Small-operation minimum gap |
| 14 | [AGAGA XOOORRR](https://codeforces.com/problemset/problem/1516/B) | CF 1516B | Equal-value segment reduction |
| 15 | [Fortune Telling](https://codeforces.com/problemset/problem/1634/B) | CF 1634B | Reachability equivalence test |

---

## 3.12 Meet-in-the-Middle [P4]

**Topics**: Splitting search spaces of size `N <= 40` into two halves (`~20` each), enumerating all half-solutions, merging via sorting + binary search or two pointers.

**Patterns**:
- Turning `O(2^N)` into `O(2^(N/2) log 2^(N/2))` handles `N <= 40` comfortably within 1 second.
- Works equally well for multi-variable equations and base-3 representations.

**Classical Questions**: Exact subset sum in `N <= 40`, bounded interval subset count, 4-way/6-way equation splits.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [4Sum](https://leetcode.com/problems/4sum/) | LC 18 | Four-tuple split intuition |
| 2 | ★ [Meet in the Middle](https://cses.fi/problemset/task/1628) | CSES 1628 | Foundational half-split sum count |
| 3 | [Closest Subsequence Sum](https://leetcode.com/problems/closest-subsequence-sum/) | LC 1755 | Closest target subset sum |
| 4 | ★ [Programming Contest](https://atcoder.jp/contests/abc184/tasks/abc184_f) | AtCoder ABC184-F | Capacity-bounded optimal subset |
| 5 | [Subset Sums](https://www.spoj.com/problems/SUBSUMS/) | SPOJ SUBSUMS | Range-bounded subset sum count |
| 6 | [ABCDEF](https://www.spoj.com/problems/ABCDEF/) | SPOJ ABCDEF | Six-variable algebraic split |
| 7 | [Good Numbers (hard version)](https://codeforces.com/problemset/problem/1249/C2) | CF 1249C2 | Large threshold power sum |

---

### Tier 3 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | BS on Answer, Sorting & Intervals, Graph DFS & Permutation Cycles, Tree Traversal, BFS, Intro DP |
| [P2] | Greedy & Heaps, 2D DP, Combinatorics & Contribution |
| [P3] | Union-Find (DSU), Constructive & Structural Observations |
| [P4] | Meet-in-the-Middle |

**Total problems in Tier 3: 163**

---

## Tier 3 Self-Audit & Checkpoint Test

### Part A: Quick Section Self-Audit
Check each box if you can design and code the technique cold without hints:
- [ ] **3.1** Write parametric binary search `check(mid)` cleanly on non-trivial constraints
- [ ] **3.2** Sort intervals/events and avoid strict-weak-ordering bugs in custom comparators
- [ ] **3.3** Decompose permutations into disjoint cycles and run grid/graph DFS cleanly
- [ ] **3.4** Aggregate subtree stats and diameters in one DFS pass
- [ ] **3.5** Model implicit state transitions and multi-source propagation via BFS
- [ ] **3.6** Formulate 1D/state-based DP recurrences cleanly without state collisions
- [ ] **3.7** Justify greedy orderings and heap-driven choices rigorously
- [ ] **3.8** Code grid DP, Edit Distance, LCS, and prefix-sum transitions cleanly
- [ ] **3.9** Apply complementary counting and per-element contribution cleanly
- [ ] **3.10** Use DSU with path compression, sizes, and reversed offline queries
- [ ] **3.11** Derive constructive patterns from small cases and bitwise/parity constraints
- [ ] **3.12** Split `N <= 40` problems in half cleanly without double-counting

> **Where to start?** Feel free to skip any checked section whose `★` problems come naturally, and pick up at the earliest unchecked `[P1]`/`[P2]` section.

### Part B: Blind Checkpoint Test (Timed Mini-Contest)
Try these **5 unseen, untagged** problems on your own in **~120 minutes** before opening the notes below:

| Test # | Problem | Source | Suggested Time |
|--------|---------|--------|----------------|
| 1 | [Flipper](https://codeforces.com/problemset/problem/1833/D) | CF 1833D | 18 min |
| 2 | [Iva & Pav](https://codeforces.com/problemset/problem/1878/E) | CF 1878E | 22 min |
| 3 | [Tea Tasting](https://codeforces.com/problemset/problem/1795/C) | CF 1795C | 25 min |
| 4 | [Data Structures Fan](https://codeforces.com/problemset/problem/1872/E) | CF 1872E | 25 min |
| 5 | [The Morning Star](https://codeforces.com/problemset/problem/1850/G) | CF 1850G | 30 min |

<details>
<summary>How to read your score &amp; where to jump in (open after trying)</summary>

- **4–5 / 5 solo AC within ~120 min:** Tier 3 is solid. Move on to **Tier 4**.
- **2–3 / 5 solo AC:** Pick up mid-tier at the sections matching whichever problems tripped you up below.
- **0–1 / 5 solo AC:** Start from **Section 3.1** (or make sure Tier 2 fundamentals feel automatic first).

| Test # | Primary Sections Tested |
|--------|-------------------------|
| 1 | `3.11` Constructive & Greedy Observations |
| 2 | `3.1` Binary Search, Bitwise Monotonicity |
| 3 | `3.1` / `3.2` Prefix Sums + Binary Search + Events |
| 4 | `3.11` Bitwise Invariants & Queries |
| 5 | `3.9` Combinatorial Pair Counting / Coordinate Hashing |

</details>

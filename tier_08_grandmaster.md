# Tier 8: Grandmaster (CF Rating 2400 – 2599)

> **Goal**: Network flows, bipartite matching, FFT/NTT, Convex Hull Trick, Suffix Automaton, Linear Algebra (Gaussian elimination & XOR basis), Advanced Combinatorics, and Min-Cost Max Flow.

At this tier you model optimization constraints as max-flow/min-cut and MCMF networks, accelerate convolutions with FFT/NTT, maintain dynamic linear envelopes via CHT and Li Chao trees, solve complex substring problems with Suffix Automatons, and compute linear bases over `GF(2)`.

> **Note (Tiers 6–10, `2100+`):** Problems from Master onward go beyond what I can personally verify from my own level (see the README disclaimer; links and formatting are still checked automatically). I'd guess people aiming here get more out of live contests and editorial upsolving than problem sheets, though I can't say for sure since I'm far from that level. Treat this mostly as a topic index if there's something specific you want to practice.

---

## 8.1 Max Flow & Min Cut [P1]

**Topics**: Dinic's algorithm (`O(V^2 E)` / `O(E√V)` unit), Max-Flow Min-Cut theorem, project selection, edge-disjoint paths.

**Patterns**:
- Dinic's current-arc optimization (`ptr[]`) is critical for passing tight time limits.
- Model `"if u chosen and v not chosen, pay C"` cleanly as directed edges in a cut graph.

**Classical Questions**: Max flow, min cut edge recovery, max-weight closure modeling.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Maxflow](https://atcoder.jp/contests/practice2/tasks/practice2_d) | AtCoder ACL-D | Grid matching flow template |
| 2 | ★ [Download Speed](https://cses.fi/problemset/task/1694) | CSES 1694 | Classic weighted max flow |
| 3 | ★ [Police Chase](https://cses.fi/problemset/task/1695) | CSES 1695 | Minimum cut edge recovery |
| 4 | [FASTFLOW - Fast Maximum Flow](https://www.spoj.com/problems/FASTFLOW/) | SPOJ FASTFLOW | High-throughput flow benchmark |
| 5 | [Soldier and Traveling](https://codeforces.com/problemset/problem/546/E) | CF 546E | Demand-constrained flow recovery |
| 6 | [Array and Operations](https://codeforces.com/problemset/problem/498/C) | CF 498C | Common divisor reduction cap |
| 7 | [Flawed Flow](https://codeforces.com/problemset/problem/269/C) | CF 269C | Valid edge orientation recovery |
| 8 | [Biologist](https://codeforces.com/problemset/problem/311/E) | CF 311E | Coupled binary choice profit |
| 9 | ★ [Petya and Graph](https://codeforces.com/problemset/problem/1082/G) | CF 1082G | Subgraph profit minus vertex cost |

---

## 8.2 Bipartite Matching [P1]

**Topics**: Hopcroft-Karp (`O(E√V)`), König's theorem, Dilworth's theorem (DAG min path cover), Hall's marriage theorem.

**Patterns**:
- Dinic on unit-capacity bipartite networks runs in `O(E√V)` naturally.
- Minimum vertex cover equals maximum matching on bipartite graphs; DAG minimum path cover converts cleanly to matching.

**Classical Questions**: Maximum bipartite matching, König vertex cover, unit-flow path extraction.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [School Dance](https://cses.fi/problemset/task/1696) | CSES 1696 | Classic bipartite matching |
| 2 | [Matching on Bipartite Graph](https://judge.yosupo.jp/problem/bipartitematching) | Library Checker | Hopcroft-Karp verification |
| 3 | [MATCHING - Fast Matching](https://www.spoj.com/problems/MATCHING/) | SPOJ MATCHING | Large bipartite matching stress test |
| 4 | ★ [Coin Grid](https://cses.fi/problemset/task/1709) | CSES 1709 | Minimum row/column cover |
| 5 | [Distinct Routes](https://cses.fi/problemset/task/1711) | CSES 1711 | Edge-disjoint path recovery |
| 6 | [Deciphering](https://codeforces.com/problemset/problem/491/C) | CF 491C | Optimal bijection cost |
| 7 | [Fox And Dinner](https://codeforces.com/problemset/problem/510/E) | CF 510E | Cycle partition by sum condition |

---

## 8.3 FFT & NTT (Polynomial Multiplication) [P2]

**Topics**: Fast Fourier Transform, Number Theoretic Transform (mod `998244353`), polynomial convolution, wildcard string matching.

**Patterns**:
- Reverse one array to turn cross-correlation shifts into standard polynomial multiplication.
- Use exact NTT mod `998244353` whenever modular output is required; split-FFT covers arbitrary moduli.

**Classical Questions**: Polynomial convolution, sum-count frequency products, wildcard matching.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Multiply Strings](https://leetcode.com/problems/multiply-strings/) | LC 43 | Digit convolution warmup |
| 2 | [POLYMUL - Polynomial Multiplication](https://www.spoj.com/problems/POLYMUL/) | SPOJ POLYMUL | Standard polynomial product |
| 3 | [Convolution](https://atcoder.jp/contests/practice2/tasks/practice2_f) | AtCoder ACL-F | Exact NTT mod `998244353` |
| 4 | [Convolution (Yosupo)](https://judge.yosupo.jp/problem/convolution_mod) | Library Checker | NTT benchmark |
| 5 | ★ [Apples and Bananas](https://cses.fi/problemset/task/2111) | CSES 2111 | Pairwise sum frequency counts |
| 6 | ★ [One Bit Positions](https://cses.fi/problemset/task/2112) | CSES 2112 | Pairwise index distance count |
| 7 | [Signal Processing](https://cses.fi/problemset/task/2113) | CSES 2113 | Sliding dot-product evaluation |
| 8 | [Yet Another String Matching Problem](https://codeforces.com/problemset/problem/954/I) | CF 954I | Substring equivalence distances |
| 9 | [Nikita and Order Statistics](https://codeforces.com/problemset/problem/993/E) | CF 993E | Subarray counts by threshold count |
| 10 | ★ [Thief in a Shop](https://codeforces.com/problemset/problem/632/E) | CF 632E | Exact K-item sum reachability |
| 11 | [Lucky Tickets](https://codeforces.com/problemset/problem/1096/G) | CF 1096G | Balanced half-digit sum counts |

---

## 8.4 Convex Hull Trick (CHT) [P2]

**Topics**: Linear function envelopes (`y = m_j x + b_j`), monotonic deque CHT (`O(N)`), dynamic `LineContainer`, Li Chao Tree (`O(N log X)`).

**Patterns**:
- Use deque CHT in `O(N)` when slopes and query points are both monotonic; otherwise use `LineContainer` or a Li Chao Tree.
- Avoid overflow during intersection checks via `__int128` cross-multiplication.

**Classical Questions**: Monster Game I & II, Commando, Frog 3, rectangle selection CHT.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Monster Game I](https://cses.fi/problemset/task/2084) | CSES 2084 | Monotonic linear envelope DP |
| 2 | ★ [Monster Game II](https://cses.fi/problemset/task/2085) | CSES 2085 | Arbitrary-slope envelope DP |
| 3 | [Line Add Get Min](https://judge.yosupo.jp/problem/line_add_get_min) | Library Checker | Dynamic line query benchmark |
| 4 | [Segment Add Get Min](https://judge.yosupo.jp/problem/segment_add_get_min) | Library Checker | Bounded-domain Li Chao Tree |
| 5 | ★ [Kalila and Dimna in the Logging Industry](https://codeforces.com/problemset/problem/319/C) | CF 319C | Classic monotonic cost DP |
| 6 | [Frog 3](https://atcoder.jp/contests/dp/tasks/dp_z) | AtCoder DP-Z | Quadratic jump cost optimization |
| 7 | [Commando](https://dmoj.ca/problem/apio10p1) | DMOJ APIO 2010 | Group partition quadratic DP |
| 8 | [NKLEAVES - Leaves](https://www.spoj.com/problems/NKLEAVES/) | SPOJ NKLEAVES | K-group weighted gather DP |
| 9 | ★ [The Fair Nut and Rectangles](https://codeforces.com/problemset/problem/1083/E) | CF 1083E | Non-nesting rectangle profit |
| 10 | [Bear and Bowling 4](https://codeforces.com/problemset/problem/660/F) | CF 660F | Weighted contiguous subarray max |

---

## 8.5 Suffix Automaton [P2]

**Topics**: `O(N)` SAM construction, endpos classes, suffix link trees, k-th distinct substring, LCS of multiple strings.

**Patterns**:
- Accumulate state frequencies bottom-up along decreasing `len[v]` instead of explicit recursion.

**Classical Questions**: Lexicographic k-th substring, multi-string LCS, occurrence-weighted substring sums.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [SUBLEX - Lex Substring Search](https://www.spoj.com/problems/SUBLEX/) | SPOJ SUBLEX | Lexicographic k-th distinct substring |
| 2 | [Longest Common Substring (Yosupo)](https://judge.yosupo.jp/problem/longest_common_substring) | Library Checker | Two-string LCS template |
| 3 | ★ [Longest Common Substring (SPOJ)](https://www.spoj.com/problems/LCS/) | SPOJ LCS | Classic linear two-string LCS |
| 4 | [LCS2 - Longest Common Substring II](https://www.spoj.com/problems/LCS2/) | SPOJ LCS2 | Multi-string longest common substring |
| 5 | [Match & Catch](https://codeforces.com/problemset/problem/427/D) | CF 427D | Shortest unique common substring |
| 6 | [Fake News (hard)](https://codeforces.com/problemset/problem/802/G3) | CF 802G3 | Pairwise substring match score |
| 7 | [String (CF 123D)](https://codeforces.com/problemset/problem/123/D) | CF 123D | Occurrence-weighted substring sum |
| 8 | [Cyclical Quest](https://codeforces.com/problemset/problem/235/C) | CF 235C | Distinct cyclic rotation matches |

---

## 8.6 Linear Algebra & Gaussian Elimination [P3]

**Topics**: Gaussian elimination over reals and `GF(2)`, matrix rank/determinant, XOR linear basis (`basis[0..60]`), online range XOR basis.

**Patterns**:
- Maintain `basis[]` from highest bit downward to test representability or maximize subset XOR in `O(log MAX)`.

**Classical Questions**: Max XOR subset, prefix/range XOR basis, modular/binary linear systems.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Maximum Xor Subset](https://cses.fi/problemset/task/3191) | CSES 3191 | Max subset XOR classic |
| 2 | [XMAX - XOR Maximization](https://www.spoj.com/problems/XMAX/) | SPOJ XMAX | Large-integer XOR basis |
| 3 | [Square Subsets](https://codeforces.com/problemset/problem/895/C) | CF 895C | Subset product square count |
| 4 | [(Zero XOR Subset)-less](https://codeforces.com/problemset/problem/1101/G) | CF 1101G | Maximum partition without zero-XOR |
| 5 | ★ [Ivan and Burgers](https://codeforces.com/problemset/problem/1100/F) | CF 1100F | Static range maximum XOR query |
| 6 | [Mahmoud and Ehab and yet another xor task](https://codeforces.com/problemset/problem/959/F) | CF 959F | Prefix subset target XOR count |
| 7 | [System of Linear Equations (Mod 2)](https://judge.yosupo.jp/problem/system_of_linear_equations_mod_2) | Library Checker | Binary linear system solver |
| 8 | [System of Linear Equations (CSES)](https://cses.fi/problemset/task/3154) | CSES 3154 | Modular Gaussian elimination |
| 9 | [Determinant of Matrix](https://judge.yosupo.jp/problem/matrix_det) | Library Checker | Modular determinant computation |
| 10 | [Broken robot](https://codeforces.com/problemset/problem/24/D) | CF 24D | Structured row expectation solver |

---

## 8.7 Advanced Combinatorics [P3]

**Topics**: Burnside's lemma & Pólya enumeration, Stirling numbers, reflected Catalan paths.

**Patterns**:
- Count symmetry orbits by averaging fixed points across group transformations.

**Classical Questions**: Necklace/grid symmetry counting, prefix-constrained Catalan, Stirling partitions.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Unique Binary Search Trees](https://leetcode.com/problems/unique-binary-search-trees/) | LC 96 | Catalan sequence warmup |
| 2 | ★ [Bracket Sequences II](https://cses.fi/problemset/task/2187) | CSES 2187 | Prefix-constrained bracket count |
| 3 | ★ [Counting Necklaces](https://cses.fi/problemset/task/2209) | CSES 2209 | Cyclic rotation symmetry |
| 4 | [Counting Grids](https://cses.fi/problemset/task/2210) | CSES 2210 | Square rotation symmetry |
| 5 | [Stirling Number of the Second Kind](https://judge.yosupo.jp/problem/stirling_number_of_the_second_kind) | Library Checker | Partition numbers mod `998244353` |
| 6 | [Cards](https://codeforces.com/problemset/problem/1278/F) | CF 1278F | Higher moments of binomials |
| 7 | [Partitions](https://codeforces.com/problemset/problem/961/G) | CF 961G | Weighted set partition sum |

---

## 8.8 Min-Cost Max Flow (MCMF) [P4]

**Topics**: Successive shortest augmenting paths (Johnson potentials + Dijkstra / SPFA), min-cost circulation/matching.

**Patterns**:
- Prefer Dijkstra with Johnson potentials over SPFA when graphs can trigger quadratic worst-case shortest path relaxations.

**Classical Questions**: Parcel delivery, min-cost assignment, disjoint K-route cost minimization.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [MinCostFlow](https://atcoder.jp/contests/practice2/tasks/practice2_e) | AtCoder ACL-E | Bounded grid min-cost flow |
| 2 | ★ [Parcel Delivery](https://cses.fi/problemset/task/2121) | CSES 2121 | Exact K-unit min-cost flow |
| 3 | ★ [Task Assignment](https://cses.fi/problemset/task/2129) | CSES 2129 | Min-cost bipartite assignment |
| 4 | [Assignment Problem](https://judge.yosupo.jp/problem/assignment) | Library Checker | Weighted bipartite matching |
| 5 | [Distinct Routes II](https://cses.fi/problemset/task/2130) | CSES 2130 | Minimum-edge K-path recovery |
| 6 | [Minimum Cost b-flow](https://judge.yosupo.jp/problem/min_cost_b_flow) | Library Checker | Supply-demand network flow |
| 7 | [Machine Programming](https://codeforces.com/problemset/problem/164/C) | CF 164C | Bounded-overlap weighted intervals |
| 8 | [Binary Tree on Plane](https://codeforces.com/problemset/problem/277/E) | CF 277E | Optimal Euclidean binary tree |
| 9 | [Matrix Problem](https://codeforces.com/problemset/problem/1913/E) | CF 1913E | Row/column degree balancing |

---

### Tier 8 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | Max Flow & Min Cut, Bipartite Matching |
| [P2] | FFT & NTT, Convex Hull Trick, Suffix Automaton |
| [P3] | Linear Algebra & Gauss/XOR Basis, Advanced Combinatorics |
| [P4] | Min-Cost Max Flow |

**Total problems in Tier 8: 71**

> [Checkpoint] **Checkpoint**: Div.1 D/E level (`2400–2599`). Use these sections selectively alongside regular contests and editorial upsolving.

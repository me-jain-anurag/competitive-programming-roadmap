# Tier 4: Expert (CF Rating 1600 – 1899)

> **Goal**: Build Div.2 D / Div.1 A consistency and handle tricky mid-contest ICPC problems cleanly. Pair hybrid structural thinking with weighted shortest paths, knapsack & interval DP, DAG DP, MST/bridges/Euler paths, string matching, modular combinatorics, and interactive binary search.

At this tier, knowing named algorithms alone stops being enough: most 1600–1899 contest problems combine a clean math/coordinate observation with light data structures or bounded brute force rather than relying on one textbook template. You pair **hybrid structural reductions, cycle modeling, and tree/array greedy arguments** with classic weighted graph, DP, string, combinatorics, game theory, and interactive techniques.

> **Skip / Placement Check:** Already competing near 1650–1900? Try the [Tier 4 Self-Audit & Checkpoint Test](#tier-4-self-audit--checkpoint-test) at the bottom to see if you're ready for Tier 5 or which Expert topics to focus on.

---

## 4.1 Structural Observations, Coordinate Order & Hybrid Thinking [P1]

**Topics**: Deriving structure on arrays, grids, permutations, and trees without heavy templates (algebraic prefix rewrites, coordinate-order monotonicity, Euclidean invariants, degree-2 cycle modeling, fix-one-parameter + fast feasibility checks).

**Patterns**:
- Before reaching for advanced data structures, test whether rearranging an equation isolates left vs. right terms (`S[r] - r == S[l] - l`).
- Fix a small/enumerable parameter (`gcd` divisor, target value, index) when bounded choices turn a hard optimization problem into a simple `O(N)`/`O(log N)` check.
- On 2D coordinates or pairs, sort by one axis and inspect monotonicity, chain structure, or parity cycles.

**Classical Questions**: Algebraic subarray splits, Euclidean differences, rank/coordinate orderings, regret heaps, simple tree greedy/DP hybrids.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Good Subarrays](https://codeforces.com/problemset/problem/1398/C) | CF 1398C | Algebraic subarray counting |
| 2 | ★ [Row GCD](https://codeforces.com/problemset/problem/1458/A) | CF 1458A | Multi-query GCD invariance |
| 3 | [Product 1 Modulo N](https://codeforces.com/problemset/problem/1514/C) | CF 1514C | Modular multiplicative subsequence |
| 4 | ★ [Potions (Hard Version)](https://codeforces.com/problemset/problem/1526/C2) | CF 1526C2 | Online prefix constraint optimization |
| 5 | ★ [Sum of Subarrays](https://atcoder.jp/contests/abc423/tasks/abc423_e) | AtCoder ABC423-E | Range-sum-of-subarray queries |
| 6 | [Forbidden Difference](https://atcoder.jp/contests/abc403/tasks/abc403_d) | AtCoder ABC403-D | Difference-avoiding array pruning |
| 7 | ★ [Pyramid Array](https://cses.fi/problemset/task/1747) | CSES 1747 | Unimodal permutation swap minimum |
| 8 | [Food Division](https://cses.fi/problemset/task/1189) | CSES 1189 | Cyclic sequence redistribution |
| 9 | ★ [Round Dance](https://codeforces.com/problemset/problem/1833/E) | CF 1833E | Bounding cyclic components |
| 10 | [Split Into Two Sets](https://codeforces.com/problemset/problem/1702/E) | CF 1702E | Pair partition feasibility |
| 11 | [Factorials and Powers of Two](https://codeforces.com/problemset/problem/1646/C) | CF 1646C | Minimal distinct decomposition |
| 12 | [To Become Max](https://codeforces.com/problemset/problem/1856/C) | CF 1856C | Bounded increment maximization |
| 13 | [Meeting on the Line](https://codeforces.com/problemset/problem/1730/B) | CF 1730B | Weighted 1D coordinate minimax |
| 14 | [Celex Update](https://codeforces.com/problemset/problem/1358/C) | CF 1358C | Distinct grid path sums |
| 15 | [Partitioning the Array](https://codeforces.com/problemset/problem/1920/C) | CF 1920C | Period-based modular equivalence |
| 16 | [Tracking Segments](https://codeforces.com/problemset/problem/1843/E) | CF 1843E | Earliest threshold segment satisfaction |
| 17 | ★ [Linova and Kingdom](https://codeforces.com/problemset/problem/1336/A) | CF 1336A | Tree depth vs subtree tradeoff |
| 18 | [Parsa's Humongous Tree](https://codeforces.com/problemset/problem/1528/A) | CF 1528A | Tree endpoint maximization |

---

## 4.2 Shortest Path Algorithms [P1]

**Topics**: Dijkstra (`O((V+E) log V)`), 0-1 BFS (deque), Bellman-Ford (negative cycles), Floyd-Warshall (all-pairs), layered / state-augmented shortest paths.

**Patterns**:
- Add extra dimensions to graph vertices (`dist[u][state]`) whenever edges have toggle/coupon/previous-color rules.
- Always discard stale priority-queue entries (`if (d > dist[u]) continue;`).

**Classical Questions**: Single/all-pairs shortest paths, negative cycle recovery, 0-1 grid BFS, state-expanded Dijkstra.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Shortest Routes I](https://cses.fi/problemset/task/1671) | CSES 1671 | Directed weighted shortest paths |
| 2 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | LC 743 | Basic weighted broadcast time |
| 3 | [Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/) | LC 1514 | Multiplicative weight path |
| 4 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | LC 1631 | Grid minimax edge path |
| 5 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | LC 778 | Grid threshold reachability |
| 6 | ★ [Min Cost Valid Path](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/) | LC 1368 | Unit-cost vs zero-cost grid moves |
| 7 | [The Two Routes](https://codeforces.com/problemset/problem/601/A) | CF 601A | Rail/road dual-graph paths |
| 8 | [Fair](https://codeforces.com/problemset/problem/986/A) | CF 986A | Small-category multi-source distances |
| 9 | ★ [Colorful Route](https://atcoder.jp/contests/abc485/tasks/abc485_e) | AtCoder ABC485-E | Consecutive-color avoidance shortest walk |
| 10 | [Find the City With Smallest Neighbors](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/) | LC 1334 | Small-graph all-pairs check |
| 11 | ★ [Shortest Routes II](https://cses.fi/problemset/task/1672) | CSES 1672 | Multi-edge all-pairs queries |
| 12 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | LC 787 | Edge-count bounded paths |
| 13 | [High Score](https://cses.fi/problemset/task/1673) | CSES 1673 | Arbitrary-weight max path |
| 14 | [Cycle Finding](https://cses.fi/problemset/task/1197) | CSES 1197 | Negative cycle recovery |
| 15 | ★ [Flight Discount](https://cses.fi/problemset/task/1195) | CSES 1195 | Coupon-augmented shortest path |
| 16 | [Investigation](https://cses.fi/problemset/task/1202) | CSES 1202 | Path count and length extremes |
| 17 | [Flight Routes](https://cses.fi/problemset/task/1196) | CSES 1196 | K shortest routes |
| 18 | [Time is Mooney](https://usaco.org/index.php?page=viewproblem2&cpid=993) | USACO Gold | Time-bounded cyclic profit DP |

---

## 4.3 Knapsack & Subset DP [P1]

**Topics**: 0/1 knapsack, unbounded knapsack, bounded knapsack (`Book Shop II` binary splitting), large-weight value-indexed DP, subset sum modulo counting.

**Patterns**:
- When weights/capacities are huge (`10^9`) but total values are small (`10^5`), swap DP state and stored value.
- Split bounded item quantities into powers of 2 (`1, 2, 4, ...`) to reduce bounded knapsack to `O(N W log count)`.

**Classical Questions**: Classic 0/1 & bounded knapsack, subset reachability, equal-sum splits, step-count knapsack.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | LC 416 | Subset balance feasibility |
| 2 | [Target Sum](https://leetcode.com/problems/target-sum/) | LC 494 | Sign-choice target count |
| 3 | [Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/) | LC 1049 | Minimum difference grouping |
| 4 | [Coin Change](https://leetcode.com/problems/coin-change/) | LC 322 | Unbounded minimal coins |
| 5 | [Coin Change II](https://leetcode.com/problems/coin-change-ii/) | LC 518 | Unbounded way counting |
| 6 | ★ [Book Shop](https://cses.fi/problemset/task/1158) | CSES 1158 | Classic 0/1 capacity DP |
| 7 | ★ [Money Sums](https://cses.fi/problemset/task/1745) | CSES 1745 | Distinct subset sum generation |
| 8 | [Book Shop II](https://cses.fi/problemset/task/1159) | CSES 1159 | Bounded copy knapsack |
| 9 | [Knapsack 1](https://atcoder.jp/contests/dp/tasks/dp_d) | AtCoder DP-D | Standard knapsack benchmark |
| 10 | ★ [Knapsack 2](https://atcoder.jp/contests/dp/tasks/dp_e) | AtCoder DP-E | Huge-capacity DP variant |
| 11 | [Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes/) | LC 474 | Two-resource budget DP |
| 12 | ★ [Two Sets II](https://cses.fi/problemset/task/1093) | CSES 1093 | Modular equal-sum partition count |
| 13 | [Profitable Schemes](https://leetcode.com/problems/profitable-schemes/) | LC 879 | Dual-bound subset counting |
| 14 | [Make Them Equal](https://codeforces.com/problemset/problem/1633/D) | CF 1633D | Reachability distance + knapsack |
| 15 | [Hoof, Paper, Scissors (Gold)](https://usaco.org/index.php?page=viewproblem2&cpid=694) | USACO Gold | Switch-limited sequence DP |

---

## 4.4 Topological Sort & DAG DP [P1]

**Topics**: Topological ordering (Kahn's queue / DFS), longest path and path counts on DAGs, lex-smallest ordering, edge-sorted graph DP.

**Patterns**:
- Directed acyclic structure guarantees subproblems appear strictly earlier in topological order.
- Sorting edges globally by weight lets you process non-DAG graphs as clean single-pass DP updates!

**Classical Questions**: Prerequisite scheduling, lex-min topological order, longest DAG path, edge-increasing walks.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | LC 210 | Prerequisite order construction |
| 2 | [Course Schedule (CSES)](https://cses.fi/problemset/task/1679) | CSES 1679 | Cycle detection + ordering |
| 3 | [Toposort](https://www.spoj.com/problems/TOPOSORT/) | SPOJ TOPOSORT | Lexicographically smallest order |
| 4 | [Course Schedule II (CSES)](https://cses.fi/problemset/task/1757) | CSES 1757 | Reverse priority DAG ordering |
| 5 | ★ [Longest Path](https://atcoder.jp/contests/dp/tasks/dp_g) | AtCoder DP-G | Classic DAG longest path |
| 6 | ★ [Longest Flight Route](https://cses.fi/problemset/task/1680) | CSES 1680 | Longest route reconstruction |
| 7 | [Game Routes](https://cses.fi/problemset/task/1681) | CSES 1681 | Directed acyclic path counting |
| 8 | [Fox And Names](https://codeforces.com/problemset/problem/510/C) | CF 510C | Inferring order from strings |
| 9 | [Substring](https://codeforces.com/problemset/problem/919/D) | CF 919D | Directed walk character bound |
| 10 | [Course Schedule IV](https://leetcode.com/problems/course-schedule-iv/) | LC 1462 | Reachability queries on DAG |
| 11 | [Increasing Walk](https://atcoder.jp/contests/abc486/tasks/abc486_e) | AtCoder ABC486-E | Strictly increasing weight graph walk |
| 12 | ★ [Milking Order](https://usaco.org/index.php?page=viewproblem2&cpid=838) | USACO Gold | Prefix feasibility + lex order |

---

## 4.5 MST & Advanced Graph Concepts [P2]

**Topics**: Kruskal's / Prim's MST, virtual super-nodes, Tarjan's bridges & articulation points, Eulerian paths & circuits (Hierholzer's algorithm).

**Patterns**:
- Add a dummy node when vertices have per-node activation costs alongside pairwise edge costs.
- Verify degree parity and non-zero connectivity conditions carefully before running Hierholzer's algorithm.

**Classical Questions**: Sparse/dense MST, super-node MST, bridges/cut vertices, directed & undirected Euler paths.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | LC 1584 | Complete coordinate MST |
| 2 | ★ [Road Reparation](https://cses.fi/problemset/task/1675) | CSES 1675 | Sparse graph MST classic |
| 3 | [Harmonious Graph](https://codeforces.com/problemset/problem/1253/D) | CF 1253D | Component interval merging |
| 4 | ★ [Make It Connected](https://codeforces.com/problemset/problem/1095/F) | CF 1095F | Weight-reduced dense MST |
| 5 | [Shichikuji and Power Grid](https://codeforces.com/problemset/problem/1245/D) | CF 1245D | Vertex/edge cost joint spanning tree |
| 6 | ★ [Critical Connections](https://leetcode.com/problems/critical-connections-in-a-network/) | LC 1192 | Bridge finding |
| 7 | [Necessary Roads](https://cses.fi/problemset/task/2076) | CSES 2076 | Graph bridge enumeration |
| 8 | [Necessary Cities](https://cses.fi/problemset/task/2077) | CSES 2077 | Cut-vertex enumeration |
| 9 | ★ [Mail Delivery](https://cses.fi/problemset/task/1691) | CSES 1691 | Undirected Eulerian circuit |
| 10 | [Teleporters Path](https://cses.fi/problemset/task/1693) | CSES 1693 | Directed Eulerian path |
| 11 | [De Bruijn Sequence](https://cses.fi/problemset/task/1692) | CSES 1692 | Binary string Euler cycle |
| 12 | [Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/) | LC 332 | Lexicographical edge tour |

---

## 4.6 Intermediate DP: LIS, Intervals & Sequences [P2]

**Topics**: `O(N log N)` Longest Increasing Subsequence, range/interval DP, sequence segmentation DP, minimax game interval DP.

**Patterns**:
- Interval DP grows by length `len = 2..N`; consider whether the transition picks the first, last, or internal split item.
- Bounded-backtracking/index-block DP (`dp[i]` forward vs backward) solves irregular sequence rules cleanly.

**Classical Questions**: `O(N log N)` LIS, slimes/balloon merging, two-player interval games, sequence block transmission.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | LC 300 | Classic increasing subsequence |
| 2 | [Number of LIS](https://leetcode.com/problems/number-of-longest-increasing-subsequence/) | LC 673 | Counting optimal subsequences |
| 3 | ★ [Increasing Subsequence](https://cses.fi/problemset/task/1145) | CSES 1145 | `O(N log N)` LIS benchmark |
| 4 | [Russian Doll Envelopes](https://leetcode.com/problems/russian-doll-envelopes/) | LC 354 | Two-dimensional nesting LIS |
| 5 | [Longest Ideal Subsequence](https://leetcode.com/problems/longest-ideal-subsequence/) | LC 2370 | Alphabet-distance DP |
| 6 | [Slimes](https://atcoder.jp/contests/dp/tasks/dp_n) | AtCoder DP-N | Adjacent merge interval DP |
| 7 | ★ [Burst Balloons](https://leetcode.com/problems/burst-balloons/) | LC 312 | End-choice range DP |
| 8 | [Minimum Score Triangulation](https://leetcode.com/problems/minimum-score-triangulation-of-polygon/) | LC 1039 | Polygon range DP |
| 9 | [Minimum Cost Tree From Leaf Values](https://leetcode.com/problems/minimum-cost-tree-from-leaf-values/) | LC 1130 | Tree-construction range DP |
| 10 | [Removal Game](https://cses.fi/problemset/task/1097) | CSES 1097 | Zero-sum interval game DP |
| 11 | [Deque](https://atcoder.jp/contests/dp/tasks/dp_l) | AtCoder DP-L | Two-ended game interval DP |
| 12 | [Palindrome Partitioning II](https://leetcode.com/problems/palindrome-partitioning-ii/) | LC 132 | Minimum palindrome cuts |
| 13 | [Snakes](https://usaco.org/index.php?page=viewproblem2&cpid=945) | USACO Gold | Partition DP with resize limits |
| 14 | ★ [Sending a Sequence Over the Network](https://codeforces.com/problemset/problem/1741/E) | CF 1741E | Bidirectional block validity DP |
| 15 | [Array Walk](https://codeforces.com/problemset/problem/1389/B) | CF 1389B | Step-budget DP with backtracking |

---

## 4.7 String Algorithms: KMP, Hashing & Trie [P2]

**Topics**: Prefix function (`pi[]`), Z-algorithm (`z[]`), double polynomial rolling hash, Trie search.

**Patterns**:
- Always use two independent bases/moduli for rolling hash on Codeforces to prevent hash collisions.
- `KMP` borders and `Z` lengths unify exact matching, string periods, and prefix/suffix occurrences in `O(N)`.

**Classical Questions**: Pattern search, borders/periods, Trie lookups, distinct substring hashing.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Implement Trie](https://leetcode.com/problems/implement-trie-prefix-tree/) | LC 208 | Prefix tree template |
| 2 | [Replace Words](https://leetcode.com/problems/replace-words/) | LC 648 | Shortest dictionary prefix lookup |
| 3 | [Map Sum Pairs](https://leetcode.com/problems/map-sum-pairs/) | LC 677 | Trie aggregated weights |
| 4 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | LC 212 | Dictionary-pruned grid search |
| 5 | ★ [String Matching](https://cses.fi/problemset/task/1753) | CSES 1753 | Linear pattern matching classic |
| 6 | [Longest Happy Prefix](https://leetcode.com/problems/longest-happy-prefix/) | LC 1392 | Border length extraction |
| 7 | [Finding Borders](https://cses.fi/problemset/task/1732) | CSES 1732 | All prefix-suffix match lengths |
| 8 | ★ [Finding Periods](https://cses.fi/problemset/task/1733) | CSES 1733 | Shortest generating periods |
| 9 | [String Functions](https://cses.fi/problemset/task/2107) | CSES 2107 | `Z` and prefix function verification |
| 10 | ★ [Password](https://codeforces.com/problemset/problem/126/B) | CF 126B | Internal substring border check |
| 11 | [MUH and Cube Walls](https://codeforces.com/problemset/problem/471/D) | CF 471D | Relative pattern matching |
| 12 | [Repeated DNA Sequences](https://leetcode.com/problems/repeated-dna-sequences/) | LC 187 | Fixed-length substring hashing |
| 13 | [Good Substrings](https://codeforces.com/problemset/problem/271/D) | CF 271D | Distinct constrained substrings |

---

## 4.8 Modular Combinatorics & Number Theory [P3]

**Topics**: `nCr mod p` precomputation, Stars & Bars, Catalan & derangements, divisor sum batching, prime-factor LCM/combinatorial constraints.

**Patterns**:
- Precomputing `fact[]` and `inv_fact[]` once lets every binomial query answer in `O(1)`.
- Harmonic/floor-quotient grouping handles divisor sums up to `10^12` cleanly in `O(√N)`.

**Classical Questions**: `nCr mod p`, Stars & Bars, derangements, Catalan brackets, divisor summation, pairwise differences mod `M`.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Binomial Coefficients](https://cses.fi/problemset/task/1079) | CSES 1079 | Batch `nCr mod p` queries |
| 2 | [Creating Strings II](https://cses.fi/problemset/task/1715) | CSES 1715 | Multiset permutations mod `p` |
| 3 | [Distributing Apples](https://cses.fi/problemset/task/1716) | CSES 1716 | Unconstrained distribution count |
| 4 | [Christmas Party](https://cses.fi/problemset/task/1717) | CSES 1717 | Fixed-point-free permutations |
| 5 | ★ [Bracket Sequences I](https://cses.fi/problemset/task/2064) | CSES 2064 | Valid bracket count |
| 6 | [Knight](https://atcoder.jp/contests/abc145/tasks/abc145_d) | AtCoder ABC145-D | Restricted grid step counting |
| 7 | [Two Arrays](https://codeforces.com/problemset/problem/1288/C) | CF 1288C | Paired monotone sequence counting |
| 8 | ★ [Triangle Coloring](https://codeforces.com/problemset/problem/1795/D) | CF 1795D | Component-wise weight combinations |
| 9 | [Bouquet](https://atcoder.jp/contests/abc156/tasks/abc156_d) | AtCoder ABC156-D | Large-`N` small-`K` binomials |
| 10 | [Advertising Agency](https://codeforces.com/problemset/problem/1475/E) | CF 1475E | Ties among top-K selections |
| 11 | ★ [Sum of Divisors](https://cses.fi/problemset/task/1082) | CSES 1082 | Large-range divisor summing |
| 12 | [Kuroni and Impossible Calculation](https://codeforces.com/problemset/problem/1305/C) | CF 1305C | Modular pairwise product |
| 13 | [Orac and LCM](https://codeforces.com/problemset/problem/1349/A) | CF 1349A | Pairwise LCM GCD extraction |

---

## 4.9 Game Theory Basics [P3]

**Topics**: Nim games, impartial WIN/LOSE DP, periodic game states, staircase Nim, tree parity games.

**Patterns**:
- Compute small-case WIN/LOSE tables on paper to detect periodic states before optimizing algebraically.
- On tree or move-exchange games, check who controls the bottleneck state just before termination.

**Classical Questions**: Standard & bounded Nim, 1D DP games, staircase game, tree leaf removal game.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Nim Game](https://leetcode.com/problems/nim-game/) | LC 292 | Single-pile invariant warmup |
| 2 | [Stones](https://atcoder.jp/contests/dp/tasks/dp_k) | AtCoder DP-K | Deterministic turn DP |
| 3 | [Stick Game](https://cses.fi/problemset/task/1729) | CSES 1729 | Precomputed reachable game states |
| 4 | [Stone Game](https://leetcode.com/problems/stone-game/) | LC 877 | Two-ended optimal play |
| 5 | [Stone Game III](https://leetcode.com/problems/stone-game-iii/) | LC 1406 | Score-differential minimax DP |
| 6 | ★ [Nim Game I](https://cses.fi/problemset/task/1730) | CSES 1730 | Multi-pile XOR invariant |
| 7 | [Nim Game II](https://cses.fi/problemset/task/1098) | CSES 1098 | Bounded subtraction game |
| 8 | ★ [Stair Game](https://cses.fi/problemset/task/1099) | CSES 1099 | Shifting-pile impartial game |
| 9 | ★ [Game On Leaves](https://codeforces.com/problemset/problem/1363/C) | CF 1363C | Target-node removal game |
| 10 | [Alice and Bob](https://codeforces.com/problemset/problem/346/A) | CF 346A | Reachable difference set game |
| 11 | [1-2-K Game](https://codeforces.com/problemset/problem/1194/D) | CF 1194D | Parameterized periodic game |

---

## 4.10 Interactive Problems & Meet-in-the-Middle Bridges [P4]

**Topics**: Flushing interactive output (`endl` / `flush`), query-budget binary search, interactive cycle/bit queries, higher-rated MITM.

**Patterns**:
- Always flush output immediately after every query and exit immediately if `-1` is returned.
- Design queries to halve the candidate space (binary search, bit-masking, or cycle chasing).

**Classical Questions**: Interactive binary search, hidden permutations, modular/bit queries, XOR subset MITM.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Guess Number Higher or Lower](https://leetcode.com/problems/guess-number-higher-or-lower/) | LC 374 | Query interface warmup |
| 2 | ★ [Hidden Integer](https://cses.fi/problemset/task/3112) | CSES 3112 | Classic interactive binary search |
| 3 | [Bear and Prime 100](https://codeforces.com/problemset/problem/679/A) | CF 679A | Query-budgeted primality test |
| 4 | [Lost Numbers](https://codeforces.com/problemset/problem/1167/B) | CF 1167B | Recovering array via products |
| 5 | ★ [Chocolate Bunny](https://codeforces.com/problemset/problem/1407/C) | CF 1407C | Asymmetric remainder queries |
| 6 | [Guessing the Greatest (easy)](https://codeforces.com/problemset/problem/1486/C1) | CF 1486C1 | Locating maximum interactively |
| 7 | [Fixed Point Guessing](https://codeforces.com/problemset/problem/1698/D) | CF 1698D | Subset count interactive search |
| 8 | ★ [Hidden Permutation](https://cses.fi/problemset/task/3139) | CSES 3139 | Sorting via comparison queries |
| 9 | [Hidden Permutations](https://codeforces.com/problemset/problem/1621/C) | CF 1621C | Interactive permutation cycle probing |
| 10 | [XOR Guessing](https://codeforces.com/problemset/problem/1207/E) | CF 1207E | Fixed-budget bit recovery |
| 11 | [Maximum Subsequence](https://codeforces.com/problemset/problem/888/E) | CF 888E | Modular meet-in-the-middle |

---

### Tier 4 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | Structural Observations & Hybrid Thinking, Shortest Paths, Knapsack DP, Topo Sort & DAG DP |
| [P2] | MST & Bridges/Euler Paths, LIS & Interval DP, String Algorithms (KMP/Z/Hashing/Trie) |
| [P3] | Modular Combinatorics & Number Theory, Game Theory Basics |
| [P4] | Interactive Problems & MITM Bridges |

**Total problems in Tier 4: 138**

---

## Tier 4 Self-Audit & Checkpoint Test

### Part A: Quick Section Self-Audit
Check each box if you can design and implement it cleanly without hints:
- [ ] **4.1** Spot algebraic rewrites, cycle modeling, or bounded parameter searches on hybrid problems
- [ ] **4.2** Write Dijkstra, 0-1 BFS, Bellman-Ford, and state-augmented shortest paths cleanly
- [ ] **4.3** Handle bounded knapsack and value-flipped DP states cleanly
- [ ] **4.4** Solve DAG DP, lex-min topo sort, and edge-sorted walks
- [ ] **4.5** Code Kruskal's MST, Tarjan's bridges, and Hierholzer's Euler tour
- [ ] **4.6** Solve `O(N log N)` LIS and range/interval DP without boundary bugs
- [ ] **4.7** Code KMP, Z-array, double rolling hash, and Trie cleanly
- [ ] **4.8** Precompute `nCr mod p` and apply divisor/LCM properties cleanly
- [ ] **4.9** Solve Nim variants and small-game DP/periodic states
- [ ] **4.10** Handle interactive I/O flushing and query-halving protocols cleanly

> **Where to start?** Skip checked sections whose `★` problems feel natural, and pick up at the earliest unchecked `[P1]`/`[P2]` section.

### Part B: Blind Checkpoint Test (Timed Mini-Contest)
Try these **5 unseen, untagged** problems on your own in **~150 minutes** before looking at the notes below:

| Test # | Problem | Source | Suggested Time |
|--------|---------|--------|----------------|
| 1 | [Shocking Arrangement](https://codeforces.com/problemset/problem/1798/D) | CF 1798D | 22 min |
| 2 | [Quiz Master](https://codeforces.com/problemset/problem/1777/C) | CF 1777C | 28 min |
| 3 | [Minimum Maximum Distance](https://codeforces.com/problemset/problem/1881/F) | CF 1881F | 30 min |
| 4 | [Don't Blame Me](https://codeforces.com/problemset/problem/1829/H) | CF 1829H | 32 min |
| 5 | [Bicycles](https://codeforces.com/problemset/problem/1915/G) | CF 1915G | 38 min |

<details>
<summary>How to read your score &amp; where to jump in (open after trying)</summary>

- **4–5 / 5 solo AC (or 3/5 cleanly with Q5) within ~150 min:** Tier 4 is solid. Move ahead to **Tier 5**.
- **2–3 / 5 solo AC:** Start at the unchecked sections matching whichever problems tripped you up below.
- **0–1 / 5 solo AC:** Start cleanly from **Section 4.1** (or strengthen Tier 3 core topics first).

| Test # | Primary Sections Tested |
|--------|-------------------------|
| 1 | `4.1` Constructive Prefix Bounds & Hybrid Greedy |
| 2 | `4.1` / `4.8` Divisor Decomposition + Sliding Window |
| 3 | `4.1` / `3.4` Tree Diameter & Marked Subtree DFS |
| 4 | `4.3` Subset / Bitmask Counting DP |
| 5 | `4.2` State-Augmented Shortest Paths |

</details>

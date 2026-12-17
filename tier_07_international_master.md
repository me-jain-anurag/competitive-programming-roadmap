# Tier 7: International Master (CF Rating 2300 – 2399)

> **Goal**: Offline query techniques, Heavy-Light Decomposition, persistent data structures, D&C/Knuth DP optimizations, Suffix Arrays, Aho-Corasick, and Computational Geometry / Sweep Line.

At this tier you unlock offline sqrt-decomposition (Mo's algorithm), HLD for arbitrary tree path updates/queries, functional persistence, quadratic-to-near-linear DP speedups (Divide & Conquer and Knuth optimizations), suffix arrays, multi-pattern automata, and geometric primitives.

> **Note (Tiers 6–10, `2100+`):** Problems from Master onward go beyond what I can personally verify from my own level (see the README disclaimer; links and formatting are still checked automatically). I'd guess people aiming here get more out of live contests and editorial upsolving than problem sheets, though I can't say for sure since I'm far from that level. Treat this mostly as a topic index if there's something specific you want to practice.

---

## 7.1 Mo's Algorithm & Offline Queries [P1]

**Topics**: Mo's algorithm (`O((N + Q)√N)`), Hilbert-curve / odd-even block ordering, Mo's with updates (`O(N^(5/3))`), Mo's on trees (Euler tour flattening).

**Patterns**:
- Sort queries by `(l / B, (l/B & 1) ? -r : r)` with `B ≈ N / √Q`.
- Add/remove one element at a time in `O(1)` or `O(log N)`; keep critical inner loops branch-minimal.
- On trees, flatten using entry/exit sequences and toggle vertex parity.

**Classical Questions**: Distinct values in range, quadratic frequency queries, Mo's with point updates, Mo's on trees.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Distinct Values Queries](https://cses.fi/problemset/task/1734) | CSES 1734 | Range distinct element count |
| 2 | ★ [D-query](https://www.spoj.com/problems/DQUERY/) | SPOJ DQUERY | Classic static distinct queries |
| 3 | [Little Elephant and Array](https://codeforces.com/problemset/problem/220/B) | CF 220B | Exact frequency-match counts |
| 4 | ★ [Powerful array](https://codeforces.com/problemset/problem/86/D) | CF 86D | Weighted frequency-square queries |
| 5 | [XOR and Favorite Number](https://codeforces.com/problemset/problem/617/E) | CF 617E | Range target-XOR subarray count |
| 6 | [FREQ2 - Most Frequent Value](https://www.spoj.com/problems/FREQ2/) | SPOJ FREQ2 | Static range mode frequency |
| 7 | [Jeff and Removing Periods](https://codeforces.com/problemset/problem/351/D) | CF 351D | Range periodic value queries |
| 8 | [COT2 - Count on Tree](https://www.spoj.com/problems/COT2/) | SPOJ COT2 | Distinct path weights on trees |
| 9 | [Machine Learning](https://codeforces.com/problemset/problem/940/F) | CF 940F | Dynamic point updates + range MEX |

---

## 7.2 Heavy-Light Decomposition (HLD) [P1]

**Topics**: Decomposing a tree into heavy chains, mapping chains to contiguous SegTree indices, path updates and path queries in `O(log^2 N)`, subtree + path combinations.

**Patterns**:
- Put the heavy child first in DFS so every heavy chain forms a contiguous range in `pos[]`.
- Climb the deeper chain head while `head[u] != head[v]`; push edge weights onto the deeper child vertex.

**Classical Questions**: Path max/sum queries with updates, edge-weight updates, path affine composition.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Path Queries II](https://cses.fi/problemset/task/2134) | CSES 2134 | Vertex update + path maximum |
| 2 | ★ [Vertex Set Path Composite](https://judge.yosupo.jp/problem/vertex_set_path_composite) | Library Checker | Non-commutative path aggregate |
| 3 | ★ [QTREE - Query on a Tree](https://www.spoj.com/problems/QTREE/) | SPOJ QTREE | Dynamic edge update + path max |
| 4 | [QTREE3](https://www.spoj.com/problems/QTREE3/) | SPOJ QTREE3 | First marked node on root path |
| 5 | [GRASSPLA - Grass Planting](https://www.spoj.com/problems/GRASSPLA/) | SPOJ GRASSPLA | Tree path edge increments |
| 6 | [GOT - Gao on a Tree](https://www.spoj.com/problems/GOT/) | SPOJ GOT | Path color membership queries |
| 7 | [Water Tree](https://codeforces.com/problemset/problem/343/D) | CF 343D | Coupled subtree and ancestor ops |
| 8 | [New Roads Queries](https://cses.fi/problemset/task/2101) | CSES 2101 | Earliest connectivity time queries |

---

## 7.3 Persistent Data Structures [P2]

**Topics**: Persistent segment trees (path copying in `O(log N)` per update), historical array versions, k-th smallest in range `[l, r]`, persistent binary tries.

**Patterns**:
- Never mutate nodes in place; allocate a new node copying unchanged children along the updated root-to-leaf path.
- Walk two historical roots simultaneously (`root[r]` and `root[l - 1]`) for static range order statistics.

**Classical Questions**: Persistent array copies, range k-th smallest, range distinct counts online.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Range Queries and Copies](https://cses.fi/problemset/task/1737) | CSES 1737 | Versioned array queries & copies |
| 2 | ★ [MKTHNUM - K-th Number](https://www.spoj.com/problems/MKTHNUM/) | SPOJ MKTHNUM | Static range k-th smallest |
| 3 | [Range Kth Smallest](https://judge.yosupo.jp/problem/range_kth_smallest) | Library Checker | Range order-statistic benchmark |
| 4 | ★ [Army Creation](https://codeforces.com/problemset/problem/813/E) | CF 813E | Online bounded-frequency count |
| 5 | [COT - Count on a Tree](https://www.spoj.com/problems/COT/) | SPOJ COT | K-th weight on tree paths |
| 6 | [Subtree Minimum Query](https://codeforces.com/problemset/problem/893/F) | CF 893F | Depth-bounded subtree minimum |
| 7 | [Till I Collapse](https://codeforces.com/problemset/problem/786/C) | CF 786C | Minimum blocks across all K |
| 8 | [Sign on Fence](https://codeforces.com/problemset/problem/484/E) | CF 484E | Max width height threshold queries |
| 9 | [MinimizOR](https://codeforces.com/problemset/problem/1665/E) | CF 1665E | Range minimum pair bitwise OR |

---

## 7.4 Divide & Conquer DP Optimization [P2]

**Topics**: D&C DP optimization (`opt[i][j] <= opt[i][j+1]`) reducing `O(K N^2)` to `O(K N log N)`, Knuth's optimization (`O(N^3) -> O(N^2)`).

**Patterns**:
- Use monotonicity of optimal split indices across fixed layers to compute row transitions via divide-and-conquer.
- Apply Knuth's bounds on interval DP whenever costs satisfy the quadrangle inequality.

**Classical Questions**: Array K-partitioning, breaking string, Knuth division.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Knuth Division](https://cses.fi/problemset/task/2088) | CSES 2088 | Optimal string splitting cost |
| 2 | [BRKSTRNG - Breaking String](https://www.spoj.com/problems/BRKSTRNG/) | SPOJ BRKSTRNG | Interval break cost minimization |
| 3 | ★ [Subarray Squares](https://cses.fi/problemset/task/2086) | CSES 2086 | K-subarray squared sum partition |
| 4 | [Houses and Schools](https://cses.fi/problemset/task/2087) | CSES 2087 | K-center L1 partition cost |
| 5 | [The Bakery](https://codeforces.com/problemset/problem/833/B) | CF 833B | K-partition distinct-count score |
| 6 | [Split the Sequence](https://oj.uz/problem/view/APIO14_sequence) | oj.uz APIO 2014 | Optimal sequence split score |
| 7 | ★ [Yet Another Minimization Problem](https://codeforces.com/problemset/problem/868/F) | CF 868F | Identical-pair partition cost |
| 8 | [Ciel and Gondolas](https://codeforces.com/problemset/problem/321/E) | CF 321E | 2D matrix partition cost |

---

## 7.5 Suffix Array & LCP Array [P2]

**Topics**: Suffix array in `O(N log N)`, Kasai's `O(N)` LCP array, RMQ on LCP, binary search over suffixes.

**Patterns**:
- `N*(N+1)/2 - sum(lcp)` gives distinct substrings immediately.
- Combine LCP array with RMQ to compare arbitrary substring LCPs in `O(1)`.

**Classical Questions**: Suffix array construction, distinct substrings, longest repeated substring, k-th substring.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Suffix Array](https://judge.yosupo.jp/problem/suffixarray) | Library Checker | Suffix sorting template |
| 2 | ★ [Distinct Substrings](https://www.spoj.com/problems/DISUBSTR/) | SPOJ DISUBSTR | Count distinct substrings |
| 3 | [New Distinct Substrings](https://www.spoj.com/problems/SUBST1/) | SPOJ SUBST1 | Large-alphabet distinct count |
| 4 | [Number of Substrings (AtCoder)](https://atcoder.jp/contests/practice2/tasks/practice2_i) | AtCoder ACL-I | Clean distinct count check |
| 5 | [Number of Substrings (Yosupo)](https://judge.yosupo.jp/problem/number_of_substrings) | Library Checker | Distinct substring verification |
| 6 | ★ [Repeating Substring](https://cses.fi/problemset/task/2106) | CSES 2106 | Longest repeated substring |
| 7 | ★ [Substring Order I](https://cses.fi/problemset/task/2108) | CSES 2108 | K-th distinct substring |
| 8 | [Longest Duplicate Substring](https://leetcode.com/problems/longest-duplicate-substring/) | LC 1044 | Max repeated substring recovery |
| 9 | [Last Substring in Lex Order](https://leetcode.com/problems/last-substring-in-lexicographical-order/) | LC 1163 | Maximum suffix comparison |
| 10 | [String (CF 128B)](https://codeforces.com/problemset/problem/128/B) | CF 128B | K-th non-distinct substring |
| 11 | [Martian Strings](https://codeforces.com/problemset/problem/149/E) | CF 149E | Non-overlapping prefix/suffix match |
| 12 | [Repeats](https://www.spoj.com/problems/REPEATS/) | SPOJ REPEATS | Maximum substring repetition power |

---

## 7.6 Aho-Corasick [P3]

**Topics**: Multi-pattern Trie automaton, BFS failure links, failure-tree subtree accumulation, DP over automaton states.

**Patterns**:
- Build failure links in BFS order; contract failure links into a tree to aggregate pattern match frequencies cleanly.

**Classical Questions**: Multi-pattern presence/counts, first match indices, forbidden-pattern DP.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Aho Corasick](https://judge.yosupo.jp/problem/aho_corasick) | Library Checker | Automaton construction check |
| 2 | ★ [Finding Patterns](https://cses.fi/problemset/task/2102) | CSES 2102 | Batch pattern existence |
| 3 | ★ [Counting Patterns](https://cses.fi/problemset/task/2103) | CSES 2103 | Multi-pattern occurrence counts |
| 4 | [Pattern Positions](https://cses.fi/problemset/task/2104) | CSES 2104 | Earliest position per pattern |
| 5 | [Word Combinations](https://cses.fi/problemset/task/1731) | CSES 1731 | Dictionary string factorization DP |
| 6 | [Stream of Characters](https://leetcode.com/problems/stream-of-characters/) | LC 1032 | Online suffix matching |
| 7 | [AHOCUR - Aho-Corasick Trie](https://www.spoj.com/problems/AHOCUR/) | SPOJ AHOCUR | Random-walk pattern avoidance |
| 8 | [String Set Queries](https://codeforces.com/problemset/problem/710/F) | CF 710F | Dynamic dictionary multi-pattern queries |
| 9 | [x-prime Substrings](https://codeforces.com/problemset/problem/1400/F) | CF 1400F | Forbidden factor elimination DP |

---

## 7.7 Computational Geometry Basics [P3]

**Topics**: 2D vectors, cross/dot product, orientation, segment intersection, Shoelace area, Pick's theorem, point-in-polygon, Andrew's monotone chain convex hull.

**Patterns**:
- Prefer exact integer cross products (`long long` / `__int128`) over floating-point angles whenever inputs are integers.

**Classical Questions**: Orientation tests, polygon area/lattice points, convex hull, Manhattan extrema.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Point Location Test](https://cses.fi/problemset/task/2189) | CSES 2189 | Point-to-line side classification |
| 2 | [Line Segment Intersection](https://cses.fi/problemset/task/2190) | CSES 2190 | General segment intersection |
| 3 | ★ [Polygon Area](https://cses.fi/problemset/task/2191) | CSES 2191 | Exact simple polygon area |
| 4 | [Point in Polygon](https://cses.fi/problemset/task/2192) | CSES 2192 | Polygon interior/boundary test |
| 5 | [Polygon Lattice Points](https://cses.fi/problemset/task/2193) | CSES 2193 | Interior vs boundary lattice counts |
| 6 | ★ [Convex Hull](https://cses.fi/problemset/task/2195) | CSES 2195 | 2D convex hull construction |
| 7 | [Static Convex Hull](https://judge.yosupo.jp/problem/static_convex_hull) | Library Checker | Convex hull verification |
| 8 | [Erect the Fence](https://leetcode.com/problems/erect-the-fence/) | LC 587 | Perimeter point enclosure |
| 9 | [Max Points on a Line](https://leetcode.com/problems/max-points-on-a-line/) | LC 149 | Collinear point grouping |
| 10 | ★ [Maximum Manhattan Distances](https://cses.fi/problemset/task/3410) | CSES 3410 | Dynamic 2D L1 extrema |

---

## 7.8 Sweep Line [P3]

**Topics**: Event line sweeping, rectangle union area, axis-aligned segment intersections, closest pair of points.

**Patterns**:
- Sort x-events and maintain active y-intervals with a balanced BST, BIT, or SegTree.

**Classical Questions**: Skyline contour, rectangle union area, axis intersections, closest Euclidean pair.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [The Skyline Problem](https://leetcode.com/problems/the-skyline-problem/) | LC 218 | Height event contour recovery |
| 2 | [Car Fleet](https://leetcode.com/problems/car-fleet/) | LC 853 | Ordered arrival-time sweep |
| 3 | [Number of Flowers in Full Bloom](https://leetcode.com/problems/number-of-flowers-in-full-bloom/) | LC 2251 | Offline interval point queries |
| 4 | [Intersection Points](https://cses.fi/problemset/task/1740) | CSES 1740 | Orthogonal segment intersections |
| 5 | ★ [Area of Rectangles](https://cses.fi/problemset/task/1741) | CSES 1741 | Axis-aligned union area |
| 6 | ★ [Minimum Euclidean Distance](https://cses.fi/problemset/task/2194) | CSES 2194 | Closest pair of 2D points |
| 7 | [Closest Pair of Points](https://judge.yosupo.jp/problem/closest_pair) | Library Checker | Closest pair verification |
| 8 | [Count The Rectangles](https://codeforces.com/problemset/problem/1194/E) | CF 1194E | Axis-aligned rectangle counting |

---

### Tier 7 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | Mo's Algorithm & Offline Queries, Heavy-Light Decomposition |
| [P2] | Persistent Data Structures, D&C & Knuth DP Optimization, Suffix Array & LCP |
| [P3] | Aho-Corasick, Computational Geometry Basics, Sweep Line |

**Total problems in Tier 7: 73**

> [Checkpoint] **Checkpoint**: Div.1 D level (`2300–2399`). Pick out the topics you actually run into in contests alongside regular virtuals and upsolving.

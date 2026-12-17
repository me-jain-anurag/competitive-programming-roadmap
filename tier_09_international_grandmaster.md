# Tier 9: International Grandmaster (CF Rating 2600 – 2899)

> **Goal**: Alien's Trick (WQS binary search), Formal Power Series / Generating Functions, Link-Cut Trees, Lagrange Interpolation, Advanced Geometry, Advanced Number Theory, and Sprague-Grundy Nimbers.

At this tier you operate at Div. 1 E/F, IOI, and ICPC World Finals breadth. You drop exact-`K` DP dimensions via convex penalties, manipulate formal power series via Newton's method, maintain dynamic forests in `O(log N)` amortized time, interpolate degree-`K` polynomials in `O(K)`, handle Minkowski/calipers geometry, factor 64-bit numbers cleanly, and evaluate complex impartial games.

> **Note (Tiers 6–10, `2100+`):** Problems from Master onward go beyond what I can personally verify from my own level (see the README disclaimer; links and formatting are still checked automatically). I'd guess people aiming here get more out of live contests and editorial upsolving than problem sheets, though I can't say for sure since I'm far from that level. Treat this mostly as a topic index if there's something specific you want to practice.

---

## 9.1 Alien's Trick (Lambda / Lagrange Relaxation) [P1]

**Topics**: WQS binary search / Lagrange multiplier penalty `λ` for convex/concave `"exact K"` DP, handling collinear ties carefully.

**Patterns**:
- Replace an `"at most / exactly K"` constraint with a per-item penalty `λ` and binary search `λ`, breaking ties consistently on equal marginal gains.

**Classical Questions**: Stock transactions in `O(N log C)`, IOI 2016 Aliens, nested WQS searches.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/) | LC 188 | K-transaction linear DP |
| 2 | ★ [Aliens](https://oj.uz/problem/view/IOI16_aliens) | oj.uz IOI 2016 | K-square enclosing optimization |
| 3 | [Guard Duty (medium)](https://codeforces.com/problemset/problem/958/E2) | CF 958E2 | Minimum K adjacent gaps |
| 4 | [Sequence](https://codeforces.com/problemset/problem/13/C) | CF 13C | Piecewise-linear convex DP |
| 5 | ★ [New Year and Handle Change](https://codeforces.com/problemset/problem/1279/F) | CF 1279F | Bounded-operation string optimization |
| 6 | [April Fools' Problem (hard)](https://codeforces.com/problemset/problem/802/M3) | CF 802M3 | Exact-K pair cost minimization |
| 7 | [Gosha is hunting](https://codeforces.com/problemset/problem/739/E) | CF 739E | Two-parameter probability relaxation |

---

## 9.2 Generating Functions [P2]

**Topics**: OGF / EGF counting, Formal Power Series operations (`inv`, `exp`, `log`, `pow`) via Newton's method in `O(N log N)`.

**Patterns**:
- Doubling precision `mod x^k -> mod x^{2k}` computes `inv`, `log`, `exp`, and `sqrt` in `O(N log N)` alongside NTT.

**Classical Questions**: FPS inverse/exp/log, integer partitions, labeled/unlabeled tree counting, subset sums.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Inv of Formal Power Series](https://judge.yosupo.jp/problem/inv_of_formal_power_series) | Library Checker | FPS inverse template |
| 2 | [Log of Formal Power Series](https://judge.yosupo.jp/problem/log_of_formal_power_series) | Library Checker | FPS logarithm benchmark |
| 3 | ★ [Exp of Formal Power Series](https://judge.yosupo.jp/problem/exp_of_formal_power_series) | Library Checker | FPS exponential benchmark |
| 4 | [Partition Function](https://judge.yosupo.jp/problem/partition_function) | Library Checker | Generating function partitions |
| 5 | [$\#_p$ Subset Sum](https://judge.yosupo.jp/problem/sharp_p_subset_sum) | Library Checker | Exact modular subset sums |
| 6 | ★ [The Child and Binary Tree](https://codeforces.com/problemset/problem/438/E) | CF 438E | Weighted binary tree counts |
| 7 | [Bandit Blues](https://codeforces.com/problemset/problem/960/G) | CF 960G | Permutation prefix/suffix maxima |
| 8 | [PolandBall and Many Other Balls](https://codeforces.com/problemset/problem/755/G) | CF 755G | All K-group match counts |

---

## 9.3 Link-Cut Trees [P2]

**Topics**: Splay-based dynamic forests (`link`, `cut`, `evert`), path aggregates in `O(log N)` amortized time, virtual subtree maintenance.

**Patterns**:
- Maintain `virtual_sum` separately from splay-subtree aggregates when queries ask for full dynamic subtree sums.

**Classical Questions**: Dynamic link/cut path sum/composite, dynamic connectivity, subtree queries.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Dynamic Tree Vertex Add Path Sum](https://judge.yosupo.jp/problem/dynamic_tree_vertex_add_path_sum) | Library Checker | Dynamic forest path sums |
| 2 | [Dynamic Tree Vertex Set Path Composite](https://judge.yosupo.jp/problem/dynamic_tree_vertex_set_path_composite) | Library Checker | Non-commutative path composite |
| 3 | [Dynamic Tree Vertex Add Subtree Sum](https://judge.yosupo.jp/problem/dynamic_tree_vertex_add_subtree_sum) | Library Checker | Dynamic forest subtree queries |
| 4 | ★ [DYNACON1 - Dynamic Tree Connectivity](https://www.spoj.com/problems/DYNACON1/) | SPOJ DYNACON1 | Online link/cut connectivity |
| 5 | [OTOCI](https://www.spoj.com/problems/OTOCI/) | SPOJ OTOCI | Online tree merges and path sums |
| 6 | [Tree or not Tree](https://codeforces.com/problemset/problem/117/E) | CF 117E | Dynamic edge-state component queries |

---

## 9.4 Lagrange Interpolation & Sum of Powers [P3]

**Topics**: Polynomial recovery from `K+1` points in `O(K)` (consecutive `x`) or `O(K log^2 K)` (arbitrary points), sum-of-powers polynomials.

**Patterns**:
- Whenever an answer in `N` proves to be a low-degree polynomial (`deg <= K`), compute `K+1` small values and interpolate `P(N)`.

**Classical Questions**: Sum of k-th powers, multipoint evaluation, polynomial DP interpolation.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [The Sum of the k-th Powers](https://codeforces.com/problemset/problem/622/F) | CF 622F | Large-N power sum evaluation |
| 2 | ★ [Polynomial Interpolation](https://judge.yosupo.jp/problem/polynomial_interpolation) | Library Checker | Arbitrary-point interpolation |
| 3 | [Multipoint Evaluation](https://judge.yosupo.jp/problem/multipoint_evaluation) | Library Checker | Batch polynomial evaluation |
| 4 | [Cowmpany Cowmpensation](https://codeforces.com/problemset/problem/995/F) | CF 995F | High-range bounded tree DP |
| 5 | [Fancy Arrays](https://codeforces.com/problemset/problem/1895/F) | CF 1895F | Large-value bounded sequences |

---

## 9.5 Advanced Computational Geometry [P3]

**Topics**: Rotating calipers, Minkowski sums of convex polygons, convex layers, Welzl's minimum enclosing circle, polar angle sweeps.

**Patterns**:
- Advance antipodal/sweep pointers monotonically around convex hulls to keep hull-pair queries linear.

**Classical Questions**: Convex layers, Minkowski sum, minimum enclosing circle, triangle sweeps.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [All Manhattan Distances](https://cses.fi/problemset/task/3411) | CSES 3411 | Exact all-pairs L1 distance sum |
| 2 | ★ [Furthest Pair of Points](https://judge.yosupo.jp/problem/furthest_pair) | Library Checker | Planar diameter computation |
| 3 | [Convex Layers](https://judge.yosupo.jp/problem/convex_layers) | Library Checker | Iterated convex hull peeling |
| 4 | [Minimum Enclosing Circle](https://judge.yosupo.jp/problem/minimum_enclosing_circle) | Library Checker | Expected linear bounding circle |
| 5 | [Geometers Anonymous Club](https://codeforces.com/problemset/problem/1195/F) | CF 1195F | Polygon sum complexity queries |
| 6 | ★ [Mogohu-Rea Idol](https://codeforces.com/problemset/problem/87/E) | CF 87E | Multi-polygon sum containment |
| 7 | [Disjoint Triangles](https://codeforces.com/problemset/problem/1025/F) | CF 1025F | Disjoint triangle pair count |

---

## 9.6 Advanced Number Theory [P3]

**Topics**: Deterministic 64-bit Miller-Rabin, Pollard's Rho factorization, CRT, Baby-Step Giant-Step discrete log, primitive roots, floor sum.

**Patterns**:
- Multiply 64-bit integers safely via `__int128` inside modular exponentiation and Pollard's Rho.

**Classical Questions**: 64-bit factorization, discrete logarithms, linear floor sums, modular power towers.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Primality Test](https://judge.yosupo.jp/problem/primality_test) | Library Checker | 64-bit deterministic primality |
| 2 | ★ [Factorize](https://judge.yosupo.jp/problem/factorize) | Library Checker | 64-bit integer factorization |
| 3 | [Discrete Logarithm](https://judge.yosupo.jp/problem/discrete_logarithm_mod) | Library Checker | General modular discrete log |
| 4 | [Primitive Root](https://judge.yosupo.jp/problem/primitive_root) | Library Checker | Multiplicative generator search |
| 5 | [Kth Root (Mod)](https://judge.yosupo.jp/problem/kth_root_mod) | Library Checker | Modular root extraction |
| 6 | [Sum of Floor of Linear](https://judge.yosupo.jp/problem/sum_of_floor_of_linear) | Library Checker | Linear floor summation |
| 7 | ★ [Floor Sum](https://atcoder.jp/contests/practice2/tasks/practice2_c) | AtCoder ACL-C | Lattice points below line |
| 8 | [Lunar New Year and a Recursive Sequence](https://codeforces.com/problemset/problem/1106/F) | CF 1106F | Multiplicative recurrence recovery |
| 9 | ★ [Power Tower](https://codeforces.com/problemset/problem/906/D) | CF 906D | Range power-tower modulo queries |

---

## 9.7 Sprague-Grundy Theory (Advanced) [P4]

**Topics**: Sprague-Grundy theorem, `mex` over successor states, XOR decomposition of independent components, DAG/grid nimbers.

**Patterns**:
- Whenever moves decompose a state into disjoint independent subgames, XOR their Grundy values.

**Classical Questions**: Splitting games, prime-exponent games, 2D region games, DAG game invariants.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Game of Stones](https://codeforces.com/problemset/problem/768/E) | CF 768E | History-restricted pile game |
| 2 | ★ [Grundy's Game](https://cses.fi/problemset/task/2207) | CSES 2207 | Unequal pile splitting game |
| 3 | [Another Game](https://cses.fi/problemset/task/2208) | CSES 2208 | Multi-pile subset subtraction |
| 4 | ★ [Arpa and a game with Mojtaba](https://codeforces.com/problemset/problem/850/C) | CF 850C | Prime-power divisor game |
| 5 | [World of Darkraft](https://codeforces.com/problemset/problem/138/D) | CF 138D | 2D grid cutting game |
| 6 | [Nullify The Matrix](https://codeforces.com/problemset/problem/1451/F) | CF 1451F | Path-decreasing matrix game |
| 7 | [Election Promises](https://codeforces.com/problemset/problem/1149/E) | CF 1149E | Arbitrary directed graph token game |

---

### Tier 9 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | Alien's Trick (WQS Binary Search) |
| [P2] | Generating Functions & FPS, Link-Cut Trees |
| [P3] | Lagrange Interpolation, Advanced Geometry, Advanced Number Theory |
| [P4] | Sprague-Grundy Theory (Advanced) |

**Total problems in Tier 9: 49**

> [Checkpoint] **Checkpoint**: Div.1 E/F & IOI/WF level (`2600–2899`). Treat this as a topic index alongside heavy live contest practice.

# Tier 5: Candidate Master (CF Rating 1900 – 2099)

> **Goal**: Combine range data structures with dynamic programming and tree algorithms. Master Segment Trees, Fenwick Trees (BIT), Bitmask DP, Tree DP, Binary Lifting / LCA, Sparse Tables, Digit DP, Probability DP, Monotonic Deques, and PBDS.

At this tier you build the core range-query and tree/bit DP machinery of competitive programming. You learn Segment Trees and Fenwick Trees for dynamic queries, Sparse Tables for `O(1)` static RMQ, Binary Lifting for `O(log N)` ancestor/LCA queries, and Policy-Based Data Structures for dynamic order statistics, alongside Bitmask DP, Tree DP, Digit DP, Expected Value DP, and Monotonic Deque optimization.

> **Skip / Placement Check:** Already comfortable around 1950–2100? Take the [Tier 5 Self-Audit & Checkpoint Test](#tier-5-self-audit--checkpoint-test) at the bottom before deciding which sections to drill.

---

## 5.1 Segment Tree (Point Update, Range Query) [P1]

**Topics**: Iterative/recursive segment tree, custom associative node merges, walking down the tree in `O(log N)`, coordinate compression.

**Patterns**:
- Store associative aggregate structs in each node (e.g. `sum`, `pref`, `suff`, `ans`) whenever queries need cross-midpoint merging.
- Walking directly down tree nodes avoids an extra binary search factor (`O(log N)` instead of `O(log^2 N)`).

**Classical Questions**: Dynamic range sum/min, prefix max queries, max subarray sum with updates, walking on tree.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Segment Tree](https://atcoder.jp/contests/practice2/tasks/practice2_j) | AtCoder ACL-J | Range max + index search |
| 2 | ★ [Dynamic Range Sum Queries](https://cses.fi/problemset/task/1648) | CSES 1648 | Point update + range sum |
| 3 | ★ [Dynamic Range Minimum Queries](https://cses.fi/problemset/task/1649) | CSES 1649 | Point update + range minimum |
| 4 | [Range Sum Query - Mutable](https://leetcode.com/problems/range-sum-query-mutable/) | LC 307 | Mutable range sum warmup |
| 5 | [My Calendar I](https://leetcode.com/problems/my-calendar-i/) | LC 729 | Ordered interval booking |
| 6 | ★ [Hotel Queries](https://cses.fi/problemset/task/1143) | CSES 1143 | First element above threshold |
| 7 | [List Removals](https://cses.fi/problemset/task/1749) | CSES 1749 | Dynamic K-th remaining element |
| 8 | [Salary Queries](https://cses.fi/problemset/task/1144) | CSES 1144 | Large-value frequency range counts |
| 9 | ★ [Prefix Sum Queries](https://cses.fi/problemset/task/2166) | CSES 2166 | Dynamic maximum prefix sum |
| 10 | [Pizzeria Queries](https://cses.fi/problemset/task/2206) | CSES 2206 | Two-direction distance queries |
| 11 | [Subarray Sum Queries](https://cses.fi/problemset/task/1190) | CSES 1190 | Dynamic max subarray sum |
| 12 | [GSS3 - Max Sum with Updates](https://www.spoj.com/problems/GSS3/) | SPOJ GSS3 | Subarray range maximum queries |
| 13 | [Sereja and Brackets](https://codeforces.com/problemset/problem/380/C) | CF 380C | Range balanced bracket length |
| 14 | [Flowers](https://atcoder.jp/contests/dp/tasks/dp_q) | AtCoder DP-Q | Weighted increasing subsequence |

---

## 5.2 Binary Indexed Tree (Fenwick Tree) [P1]

**Topics**: Point-update prefix-sum BIT, difference-array range update, offline coordinate sweep + BIT, coordinate compression.

**Patterns**:
- Fenwick Trees have half the constant factor and code size of Segment Trees for invertible associative queries (`+`, `^`).
- Offline 2D/order problems often sweep one sorted dimension while querying compressed second coordinates in a BIT.

**Classical Questions**: Dynamic prefix sums, offline inversion counting, LIS counting, coordinate-swept triple counts.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Fenwick Tree](https://atcoder.jp/contests/practice2/tasks/practice2_b) | AtCoder ACL-B | Standard BIT template |
| 2 | [Point Add Range Sum](https://judge.yosupo.jp/problem/point_add_range_sum) | Library Checker | Point update + range sum check |
| 3 | [UPDATEIT - Update the array !](https://www.spoj.com/problems/UPDATEIT/) | SPOJ UPDATEIT | Offline range add + point query |
| 4 | ★ [Increasing Subsequence II](https://cses.fi/problemset/task/1748) | CSES 1748 | Count all increasing subsequences |
| 5 | ★ [Nested Ranges Check](https://cses.fi/problemset/task/2168) | CSES 2168 | Interval containment check |
| 6 | [Count of Smaller Numbers After Self](https://leetcode.com/problems/count-of-smaller-numbers-after-self/) | LC 315 | Suffix smaller counts |
| 7 | [Count Good Triplets in an Array](https://leetcode.com/problems/count-good-triplets-in-an-array/) | LC 2179 | Order-preserving triplet count |
| 8 | [Reverse Pairs](https://leetcode.com/problems/reverse-pairs/) | LC 493 | Weighted comparison inversions |
| 9 | ★ [Enemy is weak](https://codeforces.com/problemset/problem/61/E) | CF 61E | Decreasing length-3 subsequences |
| 10 | [Moving Points](https://codeforces.com/problemset/problem/1311/F) | CF 1311F | Minimum distance of moving pairs |

---

## 5.3 Bitmask DP [P1]

**Topics**: Subset state DP (`N <= 20`), Hamiltonian paths, assignment problems, `O(3^N)` submask transitions.

**Patterns**:
- Represent chosen subsets cleanly via integer masks when `N <= 20`.
- Enumerating submasks over all masks runs in `O(3^N)` total iterations rather than `O(4^N)`.

**Classical Questions**: TSP, assignment counting, elevator rides optimization, subset partitioning.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Can I Win](https://leetcode.com/problems/can-i-win/) | LC 464 | Small subset game state DP |
| 2 | [Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/) | LC 698 | Equal-sum subset feasibility |
| 3 | [Minimum XOR Sum of Two Arrays](https://leetcode.com/problems/minimum-xor-sum-of-two-arrays/) | LC 1879 | Minimum-cost bijection |
| 4 | [Maximum Students Taking Exam](https://leetcode.com/problems/maximum-students-taking-exam/) | LC 1349 | Row-by-row profile matching |
| 5 | [Find the Shortest Superstring](https://leetcode.com/problems/find-the-shortest-superstring/) | LC 943 | Overlap path construction |
| 6 | [Kefa and Dishes](https://codeforces.com/problemset/problem/580/D) | CF 580D | Sequential bonus maximization |
| 7 | ★ [Matching](https://atcoder.jp/contests/dp/tasks/dp_o) | AtCoder DP-O | Bipartite perfect matching count |
| 8 | ★ [Hamiltonian Flights](https://cses.fi/problemset/task/1690) | CSES 1690 | Directed Hamiltonian route count |
| 9 | ★ [Elevator Rides](https://cses.fi/problemset/task/1653) | CSES 1653 | Capacity-bounded subset trips |
| 10 | ★ [Grouping](https://atcoder.jp/contests/dp/tasks/dp_u) | AtCoder DP-U | Optimal subset partitioning |
| 11 | [Little Pony and Harmony Chest](https://codeforces.com/problemset/problem/453/B) | CF 453B | Pairwise coprime replacement |
| 12 | [Fish](https://codeforces.com/problemset/problem/16/E) | CF 16E | Survival probability over subsets |

---

## 5.4 Tree DP [P2]

**Topics**: Bottom-up tree DP, independent sets and matchings on trees, distance-constrained pairs, subtree-size knapsack (`O(N^2)` amortized).

**Patterns**:
- Combine child DP tables carefully in post-order; keep independent-set states explicit (`take` vs `skip`).
- Tree knapsack summing sizes up to `min(K, sz[u])` runs in `O(NK)` total time.

**Classical Questions**: Tree matching, independent set counting, distance-K vertex pairs, vertex coloring DP.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [House Robber III](https://leetcode.com/problems/house-robber-iii/) | LC 337 | Binary tree take/skip DP |
| 2 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | LC 124 | Weighted binary tree path |
| 3 | ★ [Tree Matching](https://cses.fi/problemset/task/1130) | CSES 1130 | Maximum edge matching on tree |
| 4 | ★ [Independent Set](https://atcoder.jp/contests/dp/tasks/dp_p) | AtCoder DP-P | Valid tree coloring count |
| 5 | [Vertex Cover](https://www.spoj.com/problems/PT07X/) | SPOJ PT07X | Minimum vertex cover |
| 6 | ★ [Choosing Capital for Treeland](https://codeforces.com/problemset/problem/219/D) | CF 219D | Minimum directed edge reversals |
| 7 | [Maximum White Subtree](https://codeforces.com/problemset/problem/1324/F) | CF 1324F | Maximum component imbalance per node |
| 8 | ★ [Distance in Tree](https://codeforces.com/problemset/problem/161/D) | CF 161D | Exact-distance vertex pairs |
| 9 | [Barn Painting](https://usaco.org/index.php?page=viewproblem2&cpid=766) | USACO Gold | Fixed-node 3-coloring count |
| 10 | [Tree with Maximum Cost](https://codeforces.com/problemset/problem/1092/F) | CF 1092F | Root optimization with distances |

---

## 5.5 LCA & Binary Lifting [P2]

**Topics**: `O(N log N)` binary lifting table (`up[v][k]`), `k`-th ancestor queries, tree path distances, tree difference arrays, functional graph jumping.

**Patterns**:
- Precomputing `2^k` jumps unifies `k`-th ancestor, LCA, and functional-graph `k`-step queries.
- Offline path increments can be marked at endpoints + LCA + LCA's parent and accumulated via one DFS.

**Classical Questions**: `k`-th ancestor, LCA distance queries, path increments on trees, functional graph jumps.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Kth Ancestor of a Tree Node](https://leetcode.com/problems/kth-ancestor-of-a-tree-node/) | LC 1483 | Ancestor lifting warmup |
| 2 | ★ [Company Queries I](https://cses.fi/problemset/task/1687) | CSES 1687 | Exact ancestor jump queries |
| 3 | ★ [Company Queries II](https://cses.fi/problemset/task/1688) | CSES 1688 | Classic LCA queries |
| 4 | [Lowest Common Ancestor (Yosupo)](https://judge.yosupo.jp/problem/lca) | Library Checker | Template benchmark |
| 5 | [Jump on Tree](https://judge.yosupo.jp/problem/jump_on_tree) | Library Checker | K-th vertex on path `u -> v` |
| 6 | [LCA (SPOJ)](https://www.spoj.com/problems/LCA/) | SPOJ LCA | Multi-case tree LCA queries |
| 7 | ★ [Distance Queries](https://cses.fi/problemset/task/1135) | CSES 1135 | Unweighted tree path lengths |
| 8 | [Counting Paths](https://cses.fi/problemset/task/1136) | CSES 1136 | Offline path coverage counts |
| 9 | [Milk Visits](https://usaco.org/index.php?page=viewproblem2&cpid=970) | USACO Gold | Path color presence queries |
| 10 | [Planets Queries I](https://cses.fi/problemset/task/1750) | CSES 1750 | Fixed-step jump queries |
| 11 | [Planets Queries II](https://cses.fi/problemset/task/1160) | CSES 1160 | Reachability distance queries |

---

## 5.6 Sparse Table & RMQ [P3]

**Topics**: `O(1)` static RMQ via Sparse Table, idempotent operations (min, max, GCD, AND, OR), static GCD subarray queries.

**Patterns**:
- Only use Sparse Table `O(1)` overlap queries for idempotent associative operations (`f(a, a) == a`).
- Combine with monotonicity (distinct GCD prefixes take `<= log(max)` values) for fast range queries.

**Classical Questions**: Static range min/max, distinct subarray GCDs, synchronization bounds.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Static Range Minimum Queries](https://cses.fi/problemset/task/1647) | CSES 1647 | Foundational static RMQ |
| 2 | [Static RMQ](https://judge.yosupo.jp/problem/staticrmq) | Library Checker | `O(1)` query verification |
| 3 | [RMQSQ - Range Minimum Query](https://www.spoj.com/problems/RMQSQ/) | SPOJ RMQSQ | Classic RMQ benchmark |
| 4 | [THRBL - Catapult that ball](https://www.spoj.com/problems/THRBL/) | SPOJ THRBL | Range max inequality check |
| 5 | ★ [Array Stabilization (GCD version)](https://codeforces.com/problemset/problem/1547/F) | CF 1547F | Cyclic GCD convergence steps |
| 6 | [CGCDSSQ](https://codeforces.com/problemset/problem/475/D) | CF 475D | Subarray GCD frequency queries |

---

## 5.7 Digit DP [P3]

**Topics**: Positional digit DP with tight bounds, leading-zero states, modular/adjacency/parity digit constraints over `[L, R]`.

**Patterns**:
- Parameterize `dp[pos][tight][started][...state]` cleanly; handle `[L, R]` via prefix subtraction `solve(R) - solve(L - 1)` or two tight bounds simultaneously.

**Classical Questions**: Digit sum counts, adjacent-digit restrictions, bounded non-zero digits, periodic divisibility.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Count Numbers with Unique Digits](https://leetcode.com/problems/count-numbers-with-unique-digits/) | LC 357 | Digit-state warmup |
| 2 | [Non-negative Integers without Consecutive Ones](https://leetcode.com/problems/non-negative-integers-without-consecutive-ones/) | LC 600 | Binary digit constraint |
| 3 | [Numbers At Most N Given Digit Set](https://leetcode.com/problems/numbers-at-most-n-given-digit-set/) | LC 902 | Restricted alphabet digit count |
| 4 | [Digit Sum](https://www.spoj.com/problems/CPCRC1C/) | SPOJ CPCRC1C | Sum of digits in `[a, b]` |
| 5 | ★ [Counting Numbers](https://cses.fi/problemset/task/2220) | CSES 2220 | Adjacent distinct digits in `[a, b]` |
| 6 | ★ [Digit Sum (AtCoder)](https://atcoder.jp/contests/dp/tasks/dp_s) | AtCoder DP-S | Huge-integer modular sum count |
| 7 | [Classy Numbers](https://codeforces.com/problemset/problem/1036/C) | CF 1036C | Bounded non-zero digit count |
| 8 | [Count of Integers](https://leetcode.com/problems/count-of-integers/) | LC 2719 | Interval digit sum bounds |
| 9 | [LUCIFER - Lucifer Number](https://www.spoj.com/problems/LUCIFER/) | SPOJ LUCIFER | Positional digit difference condition |
| 10 | ★ [Magic Numbers](https://codeforces.com/problemset/problem/628/D) | CF 628D | Position-specific digit + mod M |

---

## 5.8 Probability DP & Expected Value [P3]

**Topics**: Expected value recurrences, linearity of expectation, tail-sum probability (`P(X >= k)`), self-loop equation rearrangement.

**Patterns**:
- Remember linearity of expectation does not require independence!
- Eliminate self-loops in expected-step equations algebraically (`E[s] = (1 + ...) / (1 - p_self)`).

**Classical Questions**: Dice expectations, maximum expected roll, state absorption expectations, grid expectations.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Random Pick with Weight](https://leetcode.com/problems/random-pick-with-weight/) | LC 528 | Discrete sampling lookup |
| 2 | [Knight Probability in Chessboard](https://leetcode.com/problems/knight-probability-in-chessboard/) | LC 688 | Bounded-step board probability |
| 3 | ★ [Dice Probability](https://cses.fi/problemset/task/1725) | CSES 1725 | Exact sum interval probability |
| 4 | [Coins](https://atcoder.jp/contests/dp/tasks/dp_i) | AtCoder DP-I | Bernoulli outcome distribution |
| 5 | [Soup Servings](https://leetcode.com/problems/soup-servings/) | LC 808 | Asymptotic state probability |
| 6 | [New 21 Game](https://leetcode.com/problems/new-21-game/) | LC 837 | Sliding probability recurrence |
| 7 | ★ [Little Pony and Expected Maximum](https://codeforces.com/problemset/problem/453/A) | CF 453A | Maximum roll expectation |
| 8 | [Bag of mice](https://codeforces.com/problemset/problem/148/D) | CF 148D | Alternating draw probability DP |
| 9 | [Moving Robots](https://cses.fi/problemset/task/1726) | CSES 1726 | Grid emptiness expectation |
| 10 | ★ [Sushi](https://atcoder.jp/contests/dp/tasks/dp_j) | AtCoder DP-J | Expected completion steps |

---

## 5.9 Monotonic Deque & Sliding Window Max/Min [P4]

**Topics**: `O(N)` sliding window extrema, bounded-window DP transitions, sliding window MEX/median.

**Patterns**:
- Maintain candidate indices strictly monotonic in value and pop expired indices from the front in `O(N)` amortized.

**Classical Questions**: Window min/max/MEX, bounded-step DP optimization, balanced sliding median.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | LC 239 | Fixed-window maximum |
| 2 | [Sliding Window Minimum](https://cses.fi/problemset/task/3221) | CSES 3221 | Large-input window minimum |
| 3 | ★ [Jump Game VI](https://leetcode.com/problems/jump-game-vi/) | LC 1696 | Bounded-step optimal path |
| 4 | ★ [Shortest Subarray with Sum ≥ K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | LC 862 | Signed-element minimum window |
| 5 | [Constrained Subsequence Sum](https://leetcode.com/problems/constrained-subsequence-sum/) | LC 1425 | Spaced subsequence sum |
| 6 | [Max Value of Equation](https://leetcode.com/problems/max-value-of-equation/) | LC 1499 | Bounded x-gap maximization |
| 7 | [Sliding Window Mex](https://cses.fi/problemset/task/3219) | CSES 3219 | Dynamic missing value in window |
| 8 | [Sliding Window Median](https://cses.fi/problemset/task/1076) | CSES 1076 | Dynamic window median |
| 9 | [Sliding Window Cost](https://cses.fi/problemset/task/1077) | CSES 1077 | Dynamic window equalization cost |

---

## 5.10 Policy-Based Data Structures (PBDS) [P4]

**Topics**: GNU `tree_order_statistics_node_update`, `find_by_order(k)` and `order_of_key(x)` in `O(log N)`, pair indexing for multisets.

**Patterns**:
- Pair values `(val, unique_id)` so multisets work seamlessly inside order-statistics trees.
- Consider memory limits carefully (`BIT` + coordinate compression uses far less memory than PBDS when tight).

**Classical Questions**: Dynamic K-th queries, inversion/range counts, Josephus elimination, memory-tight BIT search.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Ordered Set (Yosupo)](https://judge.yosupo.jp/problem/ordered_set) | Library Checker | Dynamic order-statistics check |
| 2 | ★ [ORDERSET](https://www.spoj.com/problems/ORDERSET/) | SPOJ ORDERSET | Online K-th and rank queries |
| 3 | ★ [Josephus Problem II](https://cses.fi/problemset/task/2163) | CSES 2163 | Large-N cyclic elimination |
| 4 | [Nested Ranges Count](https://cses.fi/problemset/task/2169) | CSES 2169 | Exact interval containment counts |
| 5 | [Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) | LC 480 | Dynamic window median queries |
| 6 | [Kth Smallest Element in Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | LC 378 | Sorted matrix order statistic |
| 7 | [Petya and Array](https://codeforces.com/problemset/problem/1042/D) | CF 1042D | Bounded-sum subarray counting |
| 8 | [Multiset](https://codeforces.com/problemset/problem/1354/D) | CF 1354D | Memory-constrained order queries |

---

### Tier 5 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | Segment Tree, Fenwick Tree (BIT), Bitmask DP |
| [P2] | Tree DP, LCA & Binary Lifting |
| [P3] | Sparse Table & RMQ, Digit DP, Probability DP & Expected Value |
| [P4] | Monotonic Deque & Sliding Extrema, Policy-Based Data Structures (PBDS) |

**Total problems in Tier 5: 100**

---

## Tier 5 Self-Audit & Checkpoint Test

### Part A: Quick Section Self-Audit
Check each box if you can design and implement it cleanly without hints:
- [ ] **5.1** Build custom-struct Segment Trees and walk down in `O(log N)`
- [ ] **5.2** Combine coordinate compression and offline sorting with Fenwick Trees
- [ ] **5.3** Formulate bitmask DP and `O(3^N)` submask transitions cleanly
- [ ] **5.4** Code bottom-up Tree DP and tree knapsack without complexity blowups
- [ ] **5.5** Implement binary lifting `up[v][k]`, LCA, and tree difference arrays
- [ ] **5.6** Know when Sparse Tables apply (`min`/`max`/`GCD`) in `O(1)`
- [ ] **5.7** Write Digit DP cleanly handling tight bounds and leading zeros
- [ ] **5.8** Apply linearity of expectation and eliminate self-loop probabilities
- [ ] **5.9** Optimize bounded-window DP transitions in `O(N)` via monotonic deque
- [ ] **5.10** Use PBDS order-statistics trees (or compressed BIT equivalents) safely

> **Where to start?** Skip checked sections whose `★` problems feel comfortable, and start at the earliest unchecked `[P1]`/`[P2]` section.

### Part B: Blind Checkpoint Test (Timed Mini-Contest)
Try these **5 unseen, untagged** problems on your own in **~180 minutes** before opening the notes below:

| Test # | Problem | Source | Suggested Time |
|--------|---------|--------|----------------|
| 1 | [Counting Arrays](https://codeforces.com/problemset/problem/1749/D) | CF 1749D | 25 min |
| 2 | [Absolute Beauty](https://codeforces.com/problemset/problem/1898/D) | CF 1898D | 30 min |
| 3 | [Vlad and Trouble at MIT](https://codeforces.com/problemset/problem/1926/G) | CF 1926G | 35 min |
| 4 | [The Great Equalizer](https://codeforces.com/problemset/problem/1862/G) | CF 1862G | 40 min |
| 5 | [Maximum Subarray](https://codeforces.com/problemset/problem/1796/D) | CF 1796D | 50 min |

<details>
<summary>How to read your score &amp; where to jump in (open after trying)</summary>

- **3–5 / 5 solo AC within ~180 min:** Tier 5 is solid. Move ahead to **Tier 6**.
- **2 / 5 solo AC:** Drill the sections matching whichever problems tripped you up below.
- **0–1 / 5 solo AC:** Start from **Section 5.1** (or patch Tier 4 fundamentals first).

| Test # | Primary Sections Tested |
|--------|-------------------------|
| 1 | `5.7` / `4.8` Counting + Number Theory |
| 2 | `5.9` / `4.1` Structural Bound Observation |
| 3 | `5.4` Tree DP |
| 4 | `5.10` / `5.1` Ordered Gap Tracking |
| 5 | `5.3` / `5.1` State-Augmented Sequence DP |

</details>

# Tier 10: Legendary Grandmaster (CF Rating 3000+)

> **Goal**: General matching, matroids, dynamic forests (ETT / DSU rollback), Palindromic Trees, randomized algorithms & implicit treaps, subset sum convolution, and specialized multi-dimensional data structures.

Problems at this level synthesize three or more deep techniques in one solution, demand tight constant-factor engineering, or draw on research-level combinatorics, matroid intersection, general matching, dynamic trees, and fast set transforms.

> **Note (Tiers 6–10, `2100+`):** Problems from Master onward go beyond what I can personally verify from my own level (see the README disclaimer; links and formatting are still checked automatically). I'd guess people aiming here get more out of live contests and editorial upsolving than problem sheets, though I can't say for sure since I'm far from that level. Treat this mostly as a topic index if there's something specific you want to practice.

---

## 10.1 Advanced Flow & Matroid Theory [P1]

**Topics**: General graph matching (Edmonds' blossom algorithm), directed MST (Chu-Liu/Edmonds), linear/graphic matroid intersection, flow-DP dualities.

**Patterns**:
- Model non-bipartite pairings with blossom contraction or cast exchange constraints into matroid intersection.

**Classical Questions**: General graph matching, directed MST, matroid intersection, advanced cut/flow duals.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Matching on General Graph](https://judge.yosupo.jp/problem/general_matching) | Library Checker | General non-bipartite matching |
| 2 | ★ [Directed MST](https://judge.yosupo.jp/problem/directedmst) | Library Checker | Minimum directed spanning arborescence |
| 3 | [Intersection of $\mathbb{F}_2$ vector spaces](https://judge.yosupo.jp/problem/intersection_of_f2_vector_spaces) | Library Checker | Linear vector space intersection |
| 4 | [Stable Marriage](https://www.spoj.com/problems/STABLEMP/) | SPOJ STABLEMP | Stable bipartite pairing |
| 5 | [Button Lock](https://codeforces.com/problemset/problem/1510/B) | CF 1510B | Minimum state-mask cover sequence |
| 6 | [Goods transportation](https://codeforces.com/problemset/problem/724/E) | CF 724E | Dense directed-capacity graph flow |
| 7 | ★ [New Year and Social Network](https://codeforces.com/problemset/problem/1284/F) | CF 1284F | Spanning tree pair bijection |

---

## 10.2 Dynamic Trees, ETT & Offline Dynamic Connectivity [P2]

**Topics**: Euler Tour Trees (ETT), dynamic subtree aggregates, DSU with rollback + Segment Tree over query timelines.

**Patterns**:
- Represent edge lifespans cleanly on a segment tree over time and DFS with rollback DSU when deletions happen offline.

**Classical Questions**: Dynamic subtree add/sum, dynamic graph components, rollback DSU on trees/queries.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Dynamic Tree Subtree Add Subtree Sum](https://judge.yosupo.jp/problem/dynamic_tree_subtree_add_subtree_sum) | Library Checker | Dynamic link/cut subtree aggregates |
| 2 | [Dynamic Graph Vertex Add Component Sum](https://judge.yosupo.jp/problem/dynamic_graph_vertex_add_component_sum) | Library Checker | Dynamic edge updates + component sum |
| 3 | ★ [Dynamic Connectivity](https://cses.fi/problemset/task/2133) | CSES 2133 | Dynamic edge add/remove components |
| 4 | [Unique Occurrences](https://codeforces.com/problemset/problem/1681/F) | CF 1681F | Unique edge-color path counting |
| 5 | [Extending Set of Points](https://codeforces.com/problemset/problem/1140/F) | CF 1140F | Dynamic 2D grid closure |

---

## 10.3 Palindromic Tree (Eertree) [P2]

**Topics**: Online `O(N)` Eertree construction, failure/suffix links, `O(N log N)` palindrome-partition DP via series links.

**Patterns**:
- Group periodic suffix palindromes cleanly via series links so palindrome factorization runs in `O(N log N)`.

**Classical Questions**: Eertree construction, palindrome enumeration, minimum palindrome partitioning.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Eertree](https://judge.yosupo.jp/problem/eertree) | Library Checker | Online palindromic tree template |
| 2 | [Enumerate Palindromes](https://judge.yosupo.jp/problem/enumerate_palindromes) | Library Checker | All maximal palindrome lengths |
| 3 | [Palindrome Pairs](https://leetcode.com/problems/palindrome-pairs/) | LC 336 | Cross-word palindrome pairs |
| 4 | [Palindrome Partition](https://codeforces.com/problemset/problem/932/G) | CF 932G | Even palindrome pairing partitions |
| 5 | [Palisection](https://codeforces.com/problemset/problem/17/E) | CF 17E | Intersecting palindrome subsegment pairs |
| 6 | ★ [Reverses](https://codeforces.com/problemset/problem/906/E) | CF 906E | Minimum disjoint reversal alignment |

---

## 10.4 Randomized Algorithms & Implicit Treaps [P3]

**Topics**: Implicit Treaps (split/merge + lazy reversal), high-probability random sampling, randomized multi-trial hashing.

**Patterns**:
- When a valid solution covers a constant fraction of elements, ~50–60 random trials amplify success probability near certainty.

**Classical Questions**: Implicit treap sequence ops, majority/factor random sampling, randomized hash checks.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Dynamic Sequence Range Affine Range Sum](https://judge.yosupo.jp/problem/dynamic_sequence_range_affine_range_sum) | Library Checker | Dynamic sequence reversal & affine |
| 2 | [Cut and Paste](https://cses.fi/problemset/task/2072) | CSES 2072 | Substring cut-and-append operations |
| 3 | [Reversals and Sums](https://cses.fi/problemset/task/2074) | CSES 2074 | Subarray reversal + range sum |
| 4 | [Love-Hate](https://codeforces.com/problemset/problem/1523/D) | CF 1523D | Maximum majority-liked subset |
| 5 | [Crypto Lights](https://codeforces.com/problemset/problem/1523/E) | CF 1523E | Expected termination steps |
| 6 | [Kuroni and the Punishment](https://codeforces.com/problemset/problem/1305/F) | CF 1305F | Minimum ops for non-unit GCD |
| 7 | ★ [Kazaee](https://codeforces.com/problemset/problem/1746/F) | CF 1746F | Range all-frequency divisibility queries |

---

## 10.5 Subset Sum Convolution & Advanced Transforms [P3]

**Topics**: Fast Walsh-Hadamard Transform (FWHT), ranked zeta/Möbius transform for subset convolution (`O(N^2 2^N)`), FPS square root and composition.

**Patterns**:
- Include popcount rank as an extra dimension to isolate disjoint-subset products in subset convolution.

**Classical Questions**: Subset convolution, bitwise AND/XOR convolution, FPS square root & composition.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Subset Convolution](https://judge.yosupo.jp/problem/subset_convolution) | Library Checker | Disjoint subset convolution |
| 2 | [Bitwise And Convolution](https://judge.yosupo.jp/problem/bitwise_and_convolution) | Library Checker | Pointwise bitwise AND transform |
| 3 | ★ [Bitwise Xor Convolution](https://judge.yosupo.jp/problem/bitwise_xor_convolution) | Library Checker | Bitwise XOR convolution benchmark |
| 4 | [Sum the Fibonacci](https://codeforces.com/problemset/problem/914/G) | CF 914G | Multi-bitwise tuple convolution |
| 5 | [Sqrt of Formal Power Series](https://judge.yosupo.jp/problem/sqrt_of_formal_power_series) | Library Checker | FPS modular square root |
| 6 | [Composition of Formal Power Series](https://judge.yosupo.jp/problem/composition_of_formal_power_series) | Library Checker | FPS functional composition |

---

## 10.6 Miscellaneous Advanced & Research-Level [P4]

**Topics**: Wavelet trees, offline 2D rectangle sums, persistent DSU, sqrt heavy-light frequency splits, shrinking binary search pruning.

**Patterns**:
- Balance heavy (`>= √N`) and light (`< √N`) frequency cases cleanly whenever a single algorithm fails both regimes.

**Classical Questions**: Wavelet tree queries, offline 2D rectangle sum, persistent DSU, research-grade tree/range tricks.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Static Range Frequency](https://judge.yosupo.jp/problem/static_range_frequency) | Library Checker | Static range frequency queries |
| 2 | [Rectangle Sum](https://judge.yosupo.jp/problem/rectangle_sum) | Library Checker | Weighted 2D point sum queries |
| 3 | [Persistent Unionfind](https://judge.yosupo.jp/problem/persistent_unionfind) | Library Checker | Versioned connectivity queries |
| 4 | [Point Set Range Sort Range Composite](https://judge.yosupo.jp/problem/point_set_range_sort_range_composite) | Library Checker | Dynamic range sort & composite |
| 5 | ★ [You Are Given a Tree](https://codeforces.com/problemset/problem/1039/D) | CF 1039D | Path packing for every K |
| 6 | [Frequency Problem (Hard Version)](https://codeforces.com/problemset/problem/1446/D2) | CF 1446D2 | Longest non-unique mode subarray |
| 7 | ★ [Souvenirs](https://codeforces.com/problemset/problem/765/F) | CF 765F | Minimum range pair difference |

---

### Tier 10 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | Advanced Flow, Matroid Theory, General Matching |
| [P2] | Dynamic Trees / ETT / Rollback DSU, Palindromic Tree (Eertree) |
| [P3] | Randomized Algorithms & Treaps, Subset Sum Convolution & FWHT |
| [P4] | Wavelet Trees, Persistent DSU, Research-Level Optimizations |

**Total problems in Tier 10: 38**

> [Checkpoint] **Checkpoint**: Legendary Grandmaster (`3000+`) topic index.

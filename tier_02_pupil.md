# Tier 2: Pupil (CF Rating 1200 – 1399)

> **Goal**: Solve Div.2 A/B and Div.3 A–C problems confidently. Build lasting intuition in prefix sums, two pointers, monotonic stacks, hash maps, binary search, bitwise reasoning, number theory, and algebraic invariants.

At this tier you move from pure coding into algorithmic problem solving. You learn to precompute range information with prefix sums, shrink search spaces with two pointers and sliding windows, track structure using stacks and frequency maps, apply binary search cleanly, analyze problems bit-by-bit, reason with elementary number theory, and use contribution/invariant arguments on 1200–1399 contest problems.

> **Skip / Placement Check:** Already hovering around 1300–1400? Try the [Tier 2 Self-Audit & Checkpoint Test](#tier-2-self-audit--checkpoint-test) at the bottom before choosing whether to skip or target specific sections.

---

## 2.1 Prefix Sums & Difference Arrays [P1]

**Topics**: 1D/2D prefix sums for `O(1)` range queries, difference arrays for `O(1)` offline range updates, prefix XOR.

**Patterns**:
- Precomputing cumulative sums/XORs converts repeated interval queries from `O(N)` to `O(1)`.
- Difference arrays record boundary changes (`diff[l] += v`, `diff[r + 1] -= v`) and reconstruct values with one final prefix scan.
- Running prefix minimums enable `O(N)` maximum subarray analysis.

**Classical Questions**: Static subarray sums, offline range increments, 2D submatrix queries, maximum subarray sum.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | LC 303 | 1D prefix warmup |
| 2 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | LC 724 | Split equilibrium check |
| 3 | ★ [Static Range Sum Queries](https://cses.fi/problemset/task/1646) | CSES 1646 | Foundational range sum queries |
| 4 | [Range Xor Queries](https://cses.fi/problemset/task/1650) | CSES 1650 | Bitwise prefix query variant |
| 5 | ★ [Maximum Subarray Sum](https://cses.fi/problemset/task/1643) | CSES 1643 | Classic subarray optimization |
| 6 | [Breed Counting](https://usaco.org/index.php?page=viewproblem2&cpid=572) | USACO Silver | Multi-category interval counts |
| 7 | [Subsequences Summing to Sevens](https://usaco.org/index.php?page=viewproblem2&cpid=595) | USACO Silver | Modular prefix tracking |
| 8 | [Hoof, Paper, Scissors](https://usaco.org/index.php?page=viewproblem2&cpid=691) | USACO Silver | Single-change prefix/suffix split |
| 9 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | LC 238 | Exclusion without division |
| 10 | ★ [GCD on Blackboard](https://atcoder.jp/contests/abc125/tasks/abc125_c) | AtCoder ABC125-C | Removing one element optimality |
| 11 | [Kuriyama Mirai's Stones](https://codeforces.com/problemset/problem/433/B) | CF 433B | Dual-order range queries |
| 12 | ★ [Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/) | LC 1109 | Offline range updates |
| 13 | [Karen and Coffee](https://codeforces.com/problemset/problem/816/B) | CF 816B | Range accumulation + threshold queries |
| 14 | [Greg and Array](https://codeforces.com/problemset/problem/295/A) | CF 295A | Multi-level range operations |
| 15 | [Range Sum Query 2D](https://leetcode.com/problems/range-sum-query-2d-immutable/) | LC 304 | 2D region queries |
| 16 | ★ [Forest Queries](https://cses.fi/problemset/task/1652) | CSES 1652 | Large-grid 2D query benchmark |

---

## 2.2 Two Pointers & Sliding Window [P1]

**Topics**: Opposite-end pointers on sorted data, monotonic variable sliding windows, fixed-size windows, multi-sum two pointers.

**Patterns**:
- Whenever extending a segment makes a condition monotonically tighter (sum, distinct count, cost), use a right-expand / left-shrink window in `O(N)`.
- Sorting first turns 2-element / 3-element pairing searches into linear scans.

**Classical Questions**: Pair/triple target sums, longest valid window, sorted two-array matching, two-ended shrinking.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Remove Duplicates from Sorted](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | LC 26 | In-place write pointer |
| 2 | ★ [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | LC 11 | Opposite-end boundary pruning |
| 3 | [Longest Substring Without Repeating](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | LC 3 | Distinct window tracking |
| 4 | [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | LC 1004 | Bounded-budget window |
| 5 | ★ [Longest X](https://atcoder.jp/contests/abc229/tasks/abc229_d) | AtCoder ABC229-D | Bounded replacement window |
| 6 | [Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | LC 713 | Counting valid windows |
| 7 | [3Sum](https://leetcode.com/problems/3sum/) | LC 15 | Sorted triplet search |
| 8 | [Sum of Three Values](https://cses.fi/problemset/task/1641) | CSES 1641 | Large-value 3-sum |
| 9 | ★ [Apartments](https://cses.fi/problemset/task/1084) | CSES 1084 | Sorted greedy allocation |
| 10 | [Ferris Wheel](https://cses.fi/problemset/task/1090) | CSES 1090 | Capacity-bounded pairing |
| 11 | [Sum of Two Values](https://cses.fi/problemset/task/1640) | CSES 1640 | Classic pair sum lookup |
| 12 | [Subarray Sums I](https://cses.fi/problemset/task/1660) | CSES 1660 | Positive-element subarray target |
| 13 | [Diamond Collector](https://usaco.org/index.php?page=viewproblem2&cpid=643) | USACO Silver | Disjoint bounded-range selection |
| 14 | [Paired Up](https://usaco.org/index.php?page=viewproblem2&cpid=738) | USACO Silver | Weighted two-ended pairing |
| 15 | [Tsundoku](https://atcoder.jp/contests/abc172/tasks/abc172_c) | AtCoder ABC172-C | Dual-prefix bounded selection |
| 16 | ★ [Books](https://codeforces.com/problemset/problem/279/B) | CF 279B | Classic bounded-cost subarray |
| 17 | ★ [Dora and Search](https://codeforces.com/problemset/problem/1793/C) | CF 1793C | Endpoint exclusion scan |
| 18 | [Friends and the Restaurant](https://codeforces.com/problemset/problem/1729/D) | CF 1729D | Net-balance group pairing |

---

## 2.3 Stacks & Queues [P1]

**Topics**: Stack (LIFO), Queue (FIFO), monotonic stacks (nearest smaller/greater), compressed/run-length simulation.

**Patterns**:
- Maintain a monotonic stack whenever each element only needs the closest preceding/following element violating monotonicity.
- Compressing identical consecutive pushes as `(value, count)` turns huge batch operations into `O(1)` amortized steps.

**Classical Questions**: Balanced brackets, next smaller/greater elements, histogram area, compressed queue simulation.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | LC 20 | Stack validation template |
| 2 | [Remove All Adjacent Duplicates In String](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/) | LC 1047 | Adjacent cancellation |
| 3 | [Strange Balls](https://atcoder.jp/contests/abc240/tasks/abc240_d) | AtCoder ABC240-D | Run-length stack cancellation |
| 4 | [Cylinder](https://atcoder.jp/contests/abc247/tasks/abc247_d) | AtCoder ABC247-D | Run-length queue simulation |
| 5 | [Min Stack](https://leetcode.com/problems/min-stack/) | LC 155 | Auxiliary minimum tracking |
| 6 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | LC 232 | Amortized dual-stack queue |
| 7 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | LC 150 | Expression evaluation |
| 8 | ★ [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | LC 496 | Monotonic stack warmup |
| 9 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | LC 739 | Nearest greater distance |
| 10 | ★ [Nearest Smaller Values](https://cses.fi/problemset/task/1645) | CSES 1645 | Classic nearest left smaller |
| 11 | [Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | LC 735 | Directional stack cancellation |
| 12 | [Street Parade](https://www.spoj.com/problems/STPAR/) | SPOJ STPAR | Reordering feasibility check |
| 13 | [Maximum Width Ramp](https://leetcode.com/problems/maximum-width-ramp/) | LC 962 | Monotonic candidate pruning |
| 14 | ★ [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | LC 42 | Bounding height calculation |
| 15 | ★ [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | LC 84 | Two-sided nearest smaller bounds |

---

## 2.4 Hash Maps & Frequency Counting [P2]

**Topics**: Fast hash/ordered maps, algebraic equation rearrangement for pair counting, prefix state hashing, anti-hack safe hashing (`std::map` / custom hash).

**Patterns**:
- Before storing a double loop `(i, j)` in a map, rearrange any equation `f(a, i, j) = 0` so `i` terms sit on one side and `j` terms sit on the other!
- On Codeforces, `std::unordered_map` can be anti-hash hacked to `O(N^2)`; use `std::map` or a custom splitmix64 hash.

**Classical Questions**: Two Sum, subarray target counts, algebraic index-value pairs, modular prefix equivalence.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Two Sum](https://leetcode.com/problems/two-sum/) | LC 1 | Complement lookup |
| 2 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | LC 49 | Canonical key grouping |
| 3 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | LC 347 | Frequency selection |
| 4 | [Registration System](https://codeforces.com/problemset/problem/4/C) | CF 4C | Incremental name disambiguation |
| 5 | ★ [Same Differences](https://codeforces.com/problemset/problem/1520/D) | CF 1520D | Pair index-value condition |
| 6 | [Divisible Pairs](https://codeforces.com/problemset/problem/1931/D) | CF 1931D | Modular pair conditions |
| 7 | [Romantic Glasses](https://codeforces.com/problemset/problem/1915/E) | CF 1915E | Alternating subarray balance |
| 8 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | LC 560 | Prefix frequency counting |
| 9 | [Contiguous Array](https://leetcode.com/problems/contiguous-array/) | LC 525 | Equal binary balance subarray |
| 10 | [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | LC 974 | Divisible subarray counting |
| 11 | ★ [Subarray Sums II](https://cses.fi/problemset/task/1661) | CSES 1661 | Signed-value subarray sums |
| 12 | [Subarray Divisibility](https://cses.fi/problemset/task/1662) | CSES 1662 | Large-N modular counting |
| 13 | ★ [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | LC 128 | Unordered streak extraction |

---

## 2.5 Basic Binary Search [P2]

**Topics**: Binary search on sorted arrays, `lower_bound` / `upper_bound`, counting occurrences in a range, monotonic query searching.

**Patterns**:
- Write one rock-solid binary search invariant (`lo`/`hi` bounds) and stick to it everywhere to avoid infinite loops.
- Storing sorted position vectors per value lets you answer `[L, R]` value-count queries in `O(log N)`.

**Classical Questions**: First/last position, rotated sorted search, frequency in `[l, r]`, monotonic prefix lookups.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Binary Search](https://leetcode.com/problems/binary-search/) | LC 704 | Exact match template |
| 2 | ★ [Find First and Last Position](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | LC 34 | Range bounds in sorted array |
| 3 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | LC 74 | 2D sorted matrix lookup |
| 4 | [Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array/) | LC 540 | Unique element in sorted pairs |
| 5 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | LC 153 | Rotated array minimum |
| 6 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | LC 33 | Rotated target search |
| 7 | ★ [Range Count Query](https://atcoder.jp/contests/abc248/tasks/abc248_d) | AtCoder ABC248-D | Subarray value frequency queries |
| 8 | [Interesting drink](https://codeforces.com/problemset/problem/706/B) | CF 706B | Budget threshold queries |
| 9 | [Worms](https://codeforces.com/problemset/problem/474/B) | CF 474B | Cumulative bucket lookup |
| 10 | ★ [Concert Tickets](https://cses.fi/problemset/task/1091) | CSES 1091 | Dynamic ordered matching |
| 11 | [K-th Not Divisible by n](https://codeforces.com/problemset/problem/1352/C) | CF 1352C | Sequence position inversion |
| 12 | ★ [Scuza](https://codeforces.com/problemset/problem/1742/E) | CF 1742E | Monotonic step queries |
| 13 | [Number of Pairs](https://codeforces.com/problemset/problem/1538/C) | CF 1538C | Bounded-sum pair counting |
| 14 | [T-primes](https://codeforces.com/problemset/problem/230/B) | CF 230B | Exact 3-divisor check |

---

## 2.6 Bit Manipulation & Independence [P2]

**Topics**: Bitwise operators, bitmasks, checking/setting bits, **bitwise independence** (solving bit-by-bit), bitwise greedy & mod powers of 2.

**Patterns**:
- Whenever operations are AND, OR, or XOR without carries, **analyze each bit `0..30` independently**!
- `0..n` prefix XOR repeats cleanly mod 4.
- MSB comparisons resolve inequalities between numbers faster than pairwise loops.

**Classical Questions**: Bit counting, bit-by-bit pair sums, MSB grouping, bit-by-bit greedy maximization.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Single Number](https://leetcode.com/problems/single-number/) | LC 136 | Self-inverse cancellation |
| 2 | [Power of Two](https://leetcode.com/problems/power-of-two/) | LC 231 | Single-bit property |
| 3 | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | LC 191 | Population count |
| 4 | [Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/) | LC 201 | Interval bitwise AND |
| 5 | [XOR Queries of a Subarray](https://leetcode.com/problems/xor-queries-of-a-subarray/) | LC 1310 | Range XOR queries |
| 6 | [Mocha and Math](https://codeforces.com/problemset/problem/1559/A) | CF 1559A | Repeated bitwise operation minimum |
| 7 | ★ [And Then There Were K](https://codeforces.com/problemset/problem/1527/A) | CF 1527A | Range AND hitting zero |
| 8 | [Raising Bacteria](https://codeforces.com/problemset/problem/579/A) | CF 579A | Doubling plus unit adds |
| 9 | [MEXor Mixup](https://codeforces.com/problemset/problem/1567/B) | CF 1567B | Prefix XOR construction |
| 10 | ★ [Fedor and New Game](https://codeforces.com/problemset/problem/467/B) | CF 467B | Bit difference comparison |
| 11 | ★ [Rock and Lever](https://codeforces.com/problemset/problem/1420/B) | CF 1420B | Pairwise AND vs XOR comparison |
| 12 | [Johnny and His Hobbies](https://codeforces.com/problemset/problem/1362/B) | CF 1362B | Set-preserving XOR key |
| 13 | [Total Hamming Distance](https://leetcode.com/problems/total-hamming-distance/) | LC 477 | Pairwise bit differences |
| 14 | ★ [Sum of All Subset XOR Totals](https://leetcode.com/problems/sum-of-all-subset-xor-totals/) | LC 1863 | Bit contribution across subsets |
| 15 | ★ [AND 0, Sum Big](https://codeforces.com/problemset/problem/1514/B) | CF 1514B | Bitwise combinatorics |
| 16 | ★ [Maximal AND](https://codeforces.com/problemset/problem/1669/H) | CF 1669H | Budgeted bitwise maximization |
| 17 | [Array Elimination](https://codeforces.com/problemset/problem/1601/A) | CF 1601A | Bit-count divisibility constraint |
| 18 | [Make Almost Equal With Mod](https://codeforces.com/problemset/problem/1909/B) | CF 1909B | Binary-level modular separation |

---

## 2.7 Basic Number Theory [P3]

**Topics**: Sieve of Eratosthenes, Euclidean GCD/LCM, `O(√N)` factorization, binary exponentiation, modular arithmetic.

**Patterns**:
- Compute `lcm(a, b)` as `(a / gcd(a, b)) * b` so intermediate multiplication doesn't overflow.
- Sieve up to `N` runs in `O(N log log N)`; checking divisors of a single `N <= 10^9` runs in `O(√N)`.

**Classical Questions**: Sieve primes, divisor enumeration, fast modular power, prime exponent decompositions.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Find GCD of Array](https://leetcode.com/problems/find-greatest-common-divisor-of-array/) | LC 1979 | Euclidean GCD basics |
| 2 | [Almost Prime](https://codeforces.com/problemset/problem/26/A) | CF 26A | Distinct prime divisor count |
| 3 | [Noldbach problem](https://codeforces.com/problemset/problem/17/A) | CF 17A | Prime sum verification |
| 4 | [Count Primes](https://leetcode.com/problems/count-primes/) | LC 204 | Sieve of Eratosthenes |
| 5 | [Sherlock and his girlfriend](https://codeforces.com/problemset/problem/776/B) | CF 776B | Divisor conflict graph coloring |
| 6 | [250 Thousand Tons of TNT](https://codeforces.com/problemset/problem/1899/B) | CF 1899B | Divisor block optimization |
| 7 | [Div Game](https://atcoder.jp/contests/abc169/tasks/abc169_d) | AtCoder ABC169-D | Distinct prime-power operations |
| 8 | ★ [Counting Divisors](https://cses.fi/problemset/task/1713) | CSES 1713 | Batch divisor counting |
| 9 | [Common Divisors](https://cses.fi/problemset/task/1081) | CSES 1081 | Maximum shared divisor across array |
| 10 | ★ [Exponentiation](https://cses.fi/problemset/task/1095) | CSES 1095 | Binary exponentiation |
| 11 | [Exponentiation II](https://cses.fi/problemset/task/1712) | CSES 1712 | Nested modular exponentiation |
| 12 | ★ [Buying Shovels](https://codeforces.com/problemset/problem/1360/D) | CF 1360D | Bounded largest divisor |
| 13 | [Omkar and Last Class of Math](https://codeforces.com/problemset/problem/1372/B) | CF 1372B | Minimal LCM split |
| 14 | [250-like Number](https://atcoder.jp/contests/abc250/tasks/abc250_d) | AtCoder ABC250-D | Sieve + prime triplet bound |

---

## 2.8 Brute Force & Complete Search [P3]

**Topics**: Exhaustive enumeration (`2^N` subsets, backtracking, N-Queens), and **CP-style small-constraint search** (bounding loops by `N * sqrt`, iterating over target sums/counts).

**Patterns**:
- When one parameter is bounded (`sum <= 2*N`, `k <= 30`, or product `a * b <= 2*N`), brute-forcing that small parameter collapses quadratic loops!
- Backtracking template: choose → recurse → undo state.

**Classical Questions**: Subset/permutation generation, constraint-pruned grid search, small-bound product/pair enumeration.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Subsets](https://leetcode.com/problems/subsets/) | LC 78 | Power set generation |
| 2 | [Permutations](https://leetcode.com/problems/permutations/) | LC 46 | Full permutation search |
| 3 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | LC 39 | Target sum backtracking |
| 4 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | LC 22 | Valid prefix pruning |
| 5 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | LC 131 | Partition backtracking |
| 6 | ★ [Creating Strings](https://cses.fi/problemset/task/1622) | CSES 1622 | Sorted unique permutations |
| 7 | ★ [Apple Division](https://cses.fi/problemset/task/1623) | CSES 1623 | Minimal difference subset split |
| 8 | [Word Search](https://leetcode.com/problems/word-search/) | LC 79 | 2D grid path backtracking |
| 9 | [Chessboard and Queens](https://cses.fi/problemset/task/1624) | CSES 1624 | Constrained board placement |
| 10 | [N-Queens](https://leetcode.com/problems/n-queens/) | LC 51 | Classic constraint search |
| 11 | [Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | LC 37 | Constraint-pruned backtracking |
| 12 | ★ [Pleasant Pairs](https://codeforces.com/problemset/problem/1541/B) | CF 1541B | Harmonic-bounded pair search |
| 13 | [Boats Competition](https://codeforces.com/problemset/problem/1399/C) | CF 1399C | Searching over small target weights |
| 14 | [Odd Selection](https://codeforces.com/problemset/problem/1363/A) | CF 1363A | Parity-constrained count casework |
| 15 | [AABCC](https://atcoder.jp/contests/abc300/tasks/abc300_d) | AtCoder ABC300-D | Bounded prime-tuple counting |

---

## 2.9 Greedy Invariants, Complexity & Contest Strategy [P3]

**Topics**: Reading constraints to pick `O(N)`/`O(N log N)` approaches, **position/contribution invariants**, and Pupil-to-Specialist contest bridges.

**Patterns**:
- Before coding, ask: "If I fix the sorted order or change a single element, how do contributions behave?"
- Track adjacent inversions, value positions, or reachable prefix sums to avoid brute-force simulation.

**Classical Questions**: Minimum missing subset sum, palindrome constructive, column contribution sums, dynamic adjacent-value lookups.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Minimize Maximum Pair Sum](https://leetcode.com/problems/minimize-maximum-pair-sum-in-array/) | LC 1877 | Optimal min-max pairing |
| 2 | [Vanya and Lanterns](https://codeforces.com/problemset/problem/492/B) | CF 492B | Max interval gap analysis |
| 3 | [Collecting Numbers](https://cses.fi/problemset/task/2216) | CSES 2216 | Position-order inversion check |
| 4 | [Binary Deque](https://codeforces.com/problemset/problem/1692/E) | CF 1692E | Longest target-sum segment |
| 5 | [Playlist](https://cses.fi/problemset/task/1141) | CSES 1141 | Longest distinct sequence |
| 6 | [Traffic Lights](https://cses.fi/problemset/task/1163) | CSES 1163 | Dynamic segment tracking |
| 7 | ★ [Missing Coin Sum](https://cses.fi/problemset/task/2183) | CSES 2183 | Reachable prefix-sum gap |
| 8 | [Palindrome Reorder](https://cses.fi/problemset/task/1755) | CSES 1755 | Frequency parity construction |
| 9 | ★ [Playing in a Casino](https://codeforces.com/problemset/problem/1808/B) | CF 1808B | Pairwise absolute difference sum |
| 10 | ★ [Plus Minus Permutation](https://codeforces.com/problemset/problem/1872/D) | CF 1872D | Divisible index score maximization |
| 11 | [Palindrome Game (easy version)](https://codeforces.com/problemset/problem/1527/B1) | CF 1527B1 | Symmetric game strategy |
| 12 | ★ [Find the Different Ones!](https://codeforces.com/problemset/problem/1927/D) | CF 1927D | Offline or precomputed range mismatch |

---

### Tier 2 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | Prefix Sums & Difference Arrays, Two Pointers & Sliding Window, Stacks & Queues |
| [P2] | Hash Maps & Frequency Counting, Basic Binary Search, Bit Manipulation & Independence |
| [P3] | Basic Number Theory, Brute Force & Complete Search, Greedy Invariants & Strategy |

**Total problems in Tier 2: 135**

---

## Tier 2 Self-Audit & Checkpoint Test

### Part A: Quick Section Self-Audit
Check each box if you can design and code it cold without hints:
- [ ] **2.1** Use 1D/2D prefix sums and difference arrays without off-by-one bugs
- [ ] **2.2** Prove monotonicity of a two-pointer window before writing it
- [ ] **2.3** Use a monotonic stack for nearest smaller/greater bounds
- [ ] **2.4** Rearrange pair conditions into one-sided hash keys (using hack-safe maps)
- [ ] **2.5** Write binary search (`lower_bound`/`upper_bound`) cleanly on rotated or monotonic queries
- [ ] **2.6** Solve bitwise problems independently per bit `0..30`
- [ ] **2.7** Code Sieve, Euclidean GCD, and binary exponentiation without overflow
- [ ] **2.8** Recognize when small derived bounds let bounded brute force run fast
- [ ] **2.9** Analyze invariants and sorted contributions without template hints

> **Where to start?** If you can honestly check off a section and solve its `★` problems on your own, skip it and start at the earliest unchecked `[P1]`/`[P2]` topic.

### Part B: Blind Checkpoint Test (Timed Mini-Contest)
Try these **5 unseen, untagged** problems on your own in **~90 minutes** before opening the notes below:

| Test # | Problem | Source | Suggested Time |
|--------|---------|--------|----------------|
| 1 | [Assembly via Minimums](https://codeforces.com/problemset/problem/1857/C) | CF 1857C | 12 min |
| 2 | [Vika and the Bridge](https://codeforces.com/problemset/problem/1848/B) | CF 1848B | 18 min |
| 3 | [Rudolf and Snowflakes (simple version)](https://codeforces.com/problemset/problem/1846/E1) | CF 1846E1 | 18 min |
| 4 | [Particles](https://codeforces.com/problemset/problem/1844/C) | CF 1844C | 20 min |
| 5 | [Strong Vertices](https://codeforces.com/problemset/problem/1857/D) | CF 1857D | 22 min |

<details>
<summary>How to read your score &amp; where to jump in (open after trying)</summary>

- **4–5 / 5 solo AC within ~90 min:** Tier 2 is solid. Move straight to **Tier 3**.
- **2–3 / 5 solo AC:** Jump to the sections matching whichever problems tripped you up below.
- **0–1 / 5 solo AC:** Start from **Section 2.1** (or double-check Tier 1 `[P1]` fundamentals first).

| Test # | Primary Sections Tested |
|--------|-------------------------|
| 1 | `2.9` Greedy & Frequency Ordering |
| 2 | `2.4` Hash Maps / Index Gaps |
| 3 | `2.8` Bounded Complete Search, `2.7` Number Theory |
| 4 | `2.9` Parity-Index Invariants, `2.1` Prefix Thinking |
| 5 | `2.4` / `2.5` Algebraic Rearrangement + Sorting |

</details>

# The Ultimate Competitive Programming Roadmap

```text
   ____ ____    ____                 _                 
  / ___|  _ \  |  _ \ ___  __ _  __| |_ __ ___   __ _ _ __  
 | |   | |_) | | |_) / _ \/ _` |/ _` | '_ ` _ \ / _` | '_ \ 
 | |___|  __/  |  _ < (_) | (_| | (_| | | | | | | (_| | |_) |
  \____|_|     |_| \_\___/ \__,_|\__,_|_| |_| |_|\__,_| .__/ 
                                                      |_|    
```
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](CONTRIBUTING.md)
[![Problems](https://img.shields.io/badge/Problems-952-orange.svg)]()

> A structured, progressive guide from **Newbie** to **Legendary Grandmaster**.
> Features **952 curated practice problems** plus **30 blind checkpoint problems** (all verified with English statements and free access)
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
| 1 | [**Newbie**](tier_01_newbie.md) | < 1200 | `tier_01_newbie.md` | 103 | 5 |
| 2 | [**Pupil**](tier_02_pupil.md) | 1200 – 1399 | `tier_02_pupil.md` | 135 | 5 |
| 3 | [**Specialist**](tier_03_specialist.md) | 1400 – 1599 | `tier_03_specialist.md` | 163 | 5 |
| 4 | [**Expert**](tier_04_expert.md) | 1600 – 1899 | `tier_04_expert.md` | 138 | 5 |
| 5 | [**Candidate Master**](tier_05_candidate_master.md) | 1900 – 2099 | `tier_05_candidate_master.md` | 100 | 5 |
| 6 | [**Master**](tier_06_master.md) | 2100 – 2299 | `tier_06_master.md` | 82 | 5 |
| 7 | [**International Master**](tier_07_international_master.md) | 2300 – 2399 | `tier_07_international_master.md` | 73 | - |
| 8 | [**Grandmaster**](tier_08_grandmaster.md) | 2400 – 2599 | `tier_08_grandmaster.md` | 71 | - |
| 9 | [**International Grandmaster**](tier_09_international_grandmaster.md) | 2600 – 2899 | `tier_09_international_grandmaster.md` | 49 | - |
| 10 | [**Legendary Grandmaster**](tier_10_legendary_grandmaster.md) | 3000+ | `tier_10_legendary_grandmaster.md` | 38 | - |
| | | | **Total** | **952** | **30** |

> **Note on Tiers 6–10 (`2100+`):** Problems from Master onward go beyond what I can personally verify from my own level. My guess is that once you're around Master, regular contests and upsolving on your own help more than following a sheet, though I can't say for sure since I'm still far from that level. Links and formatting are still checked automatically across all 10 tiers.

---

## Topic Coverage by Tier

| Tier | Key Topics |
|------|------------|
| **1. Newbie** | I/O, Math, Strings, Arrays, Sorting, Simulation, Intro Greedy, Recursion, Parity |
| **2. Pupil** | Prefix Sums, Two Pointers, Stacks/Queues, Hash Maps, Binary Search, Bitwise Independence, Number Theory, Complete Search, Invariants |
| **3. Specialist** | BS on Answer, Intervals/Sorting, DFS & Permutation Cycles, Trees, BFS, Intro DP, Greedy/Heaps, 2D DP, Combinatorics & Contribution, DSU, Constructive, MITM |
| **4. Expert** | Structural/Hybrid Thinking, Shortest Paths, Knapsack, Topo Sort & DAG DP, MST/Bridges/Euler, LIS/Interval DP, KMP/Z/Trie, Modular Combinatorics, Games, Interactive/MITM |
| **5. Candidate Master** | Segment Tree, BIT, Bitmask DP, Tree DP, LCA/Binary Lifting, Sparse Table, Digit DP, Probability DP, Mono Deque, PBDS |
| **6. Master** | Lazy SegTree, Euler Tour/Sack, Re-rooting DP, SOS DP, SCCs/2-SAT, Inclusion-Exclusion, Matrix Exp, Centroid Decomp, Regret Greedy |
| **7. Intl. Master** | Mo's Algorithm, HLD, Persistent Data Structures, D&C/Knuth DP, Suffix Array, Aho-Corasick, Geometry, Sweep Line |
| **8. Grandmaster** | Max Flow/Min Cut, Bipartite Matching, FFT/NTT, CHT/Li Chao, Suffix Automaton, Linear Algebra/XOR Basis, Burnside, MCMF |
| **9. Intl. GM** | Alien's Trick (WQS), Generating Functions/FPS, Link-Cut Trees, Lagrange Interpolation, Advanced Geometry/NT, Sprague-Grundy |
| **10. LGM** | General Matching/Matroids, ETT/Rollback DSU, Eertree, Randomized/Treaps, Subset Sum Convolution, Wavelet Trees |

---

*Start from Tier 1 (Newbie) and work upward, or use the checkpoint tests at the bottom of Tiers 1–6 to find your starting spot.*

# Tier 1: Newbie (CF Rating < 1200)

> **Goal**: Translate thoughts into code flawlessly. Learn basic complexities, clean implementation, and foundational greedy/invariant reasoning from the start.

At this tier you build the absolute foundations of competitive programming: fast I/O, integer bounds, array and string manipulation, elementary math, simple greedy choices, basic recursion, and parity/invariant arguments. By the end of Tier 1 you will comfortably solve most Div.2 A / Div.3 A–B problems and simple array/string tasks without getting tripped up by edge cases or overflow.

> **Skip / Placement Check:** Already comfortable with Div.2 A problems? Try the [Tier 1 Self-Audit & Checkpoint Test](#tier-1-self-audit--checkpoint-test) at the bottom before deciding whether to start here or jump to Tier 2.

---

## 1.1 Basic I/O, Data Types & Control Flow [P1]

**Topics**: Fast I/O (`ios::sync_with_stdio(false); cin.tie(nullptr);`), integer overflow (`int` vs `long long`), loops, conditionals, type casting.

**Patterns**:
- Check early if intermediate values or answers can exceed `2^31 - 1`; use `long long` by default in C++.
- Read the exact input/output specification and boundary constraints before writing code.
- Use `'\n'` instead of `endl` unless solving an interactive problem.

**Classical Questions**: Multi-case input handling, arithmetic bounds, simple run tracking, simulation loops.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Watermelon](https://codeforces.com/problemset/problem/4/A) | CF 4A | Elementary parity condition |
| 2 | ★ [Way Too Long Words](https://codeforces.com/problemset/problem/71/A) | CF 71A | Conditional string formatting |
| 3 | ★ [Team](https://codeforces.com/problemset/problem/231/A) | CF 231A | Basic condition counting |
| 4 | [Boy or Girl](https://codeforces.com/problemset/problem/236/A) | CF 236A | Distinct character counting |
| 5 | [Wrong Subtraction](https://codeforces.com/problemset/problem/977/A) | CF 977A | Simple step-by-step loop |
| 6 | [Stones on the Table](https://codeforces.com/problemset/problem/266/A) | CF 266A | Adjacent element scanning |
| 7 | ★ [Soldier and Bananas](https://codeforces.com/problemset/problem/546/A) | CF 546A | Arithmetic series and lower clamping |
| 8 | [Fizz Buzz](https://leetcode.com/problems/fizz-buzz/) | LC 412 | Branching divisibility rules |
| 9 | [Palindrome Number](https://leetcode.com/problems/palindrome-number/) | LC 9 | Digit-level symmetry check |
| 10 | ★ [Weird Algorithm](https://cses.fi/problemset/task/1068) | CSES 1068 | Iterative simulation with 64-bit values |
| 11 | ★ [Missing Number](https://cses.fi/problemset/task/1083) | CSES 1083 | Sequence sum and overflow handling |
| 12 | [Football](https://codeforces.com/problemset/problem/96/A) | CF 96A | Consecutive streak tracking |
| 13 | [Theatre Square](https://codeforces.com/problemset/problem/1/A) | CF 1A | Integer ceiling multiplication |

---

## 1.2 Simple Math & Number Properties [P1]

**Topics**: Divisibility, modular arithmetic basics, parity, floor/ceil integer division, digit manipulation, basic counting formulas.

**Patterns**:
- Integer ceiling of `a / b` (positive integers) avoids floating-point precision issues: `(a + b - 1) / b`.
- Estimate worst-case complexity from constraints: `N <= 10^6` expects `O(N)`, while `N <= 10^3` allows `O(N^2)`.
- Test small cases by hand to spot repeating cycles, parity patterns, or closed forms.

**Classical Questions**: Integer ceiling tiling, closed-form alternating sums, base-10/26 decomposition, grid coordinate patterns.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Domino Piling](https://codeforces.com/problemset/problem/50/A) | CF 50A | Grid packing bound |
| 2 | ★ [Calculating Function](https://codeforces.com/problemset/problem/486/A) | CF 486A | Closed-form evaluation for large N |
| 3 | [Beautiful Matrix](https://codeforces.com/problemset/problem/263/A) | CF 263A | Grid distance calculation |
| 4 | [Helpful Maths](https://codeforces.com/problemset/problem/339/A) | CF 339A | Expression parsing and sorting |
| 5 | ★ [Sum of Round Numbers](https://codeforces.com/problemset/problem/1352/A) | CF 1352A | Base-10 decomposition |
| 6 | [Subtract the Product and Sum of Digits](https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/) | LC 1281 | Digit extraction loop |
| 7 | [Excel Sheet Column Number](https://leetcode.com/problems/excel-sheet-column-number/) | LC 171 | Positional base conversion |
| 8 | ★ [Even Odds](https://codeforces.com/problemset/problem/318/A) | CF 318A | Sequence indexing without building the array |
| 9 | [Arpa's Hard Exam](https://codeforces.com/problemset/problem/742/A) | CF 742A | Power periodicity |
| 10 | [Lucky Division](https://codeforces.com/problemset/problem/122/A) | CF 122A | Small divisor enumeration |
| 11 | [Road To Zero](https://codeforces.com/problemset/problem/1342/A) | CF 1342A | Operation cost comparison |
| 12 | ★ [Trailing Zeros](https://cses.fi/problemset/task/1618) | CSES 1618 | Factorial factor counting |
| 13 | [Number Spiral](https://cses.fi/problemset/task/1071) | CSES 1071 | Grid coordinate pattern analysis |
| 14 | ★ [Two Knights](https://cses.fi/problemset/task/1072) | CSES 1072 | Direct counting with constraint exclusions |

---

## 1.3 Basic Strings & Character Manipulation [P1]

**Topics**: String traversal, ASCII operations, substrings, frequency arrays of size 26, balance checking.

**Patterns**:
- Map lowercase English letters cleanly via `s[i] - 'a'` into fixed-size arrays instead of heavy hash maps.
- Check split/balance properties using running counts over characters.

**Classical Questions**: Case conversion, palindrome checks, frequency matching, string splitting, bracket balancing.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | ★ [Bit++](https://codeforces.com/problemset/problem/282/A) | CF 282A | Command string evaluation |
| 2 | [Word](https://codeforces.com/problemset/problem/59/A) | CF 59A | Case count thresholding |
| 3 | [Word Capitalization](https://codeforces.com/problemset/problem/281/A) | CF 281A | ASCII character adjustment |
| 4 | [Translation](https://codeforces.com/problemset/problem/41/A) | CF 41A | Reversed string comparison |
| 5 | [Petya and Strings](https://codeforces.com/problemset/problem/112/A) | CF 112A | Case-insensitive lexicographic order |
| 6 | [Short Substrings](https://codeforces.com/problemset/problem/1367/A) | CF 1367A | Reconstruction from adjacent overlaps |
| 7 | [Square String?](https://codeforces.com/problemset/problem/1619/A) | CF 1619A | Half-string comparison |
| 8 | [Reverse String](https://leetcode.com/problems/reverse-string/) | LC 344 | In-place two-ended swap |
| 9 | ★ [First Unique Character](https://leetcode.com/problems/first-unique-character-in-a-string/) | LC 387 | Fixed-alphabet frequency array |
| 10 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | LC 242 | Character frequency matching |
| 11 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | LC 125 | Filtered two-pointer comparison |
| 12 | ★ [Repetitions](https://cses.fi/problemset/task/1069) | CSES 1069 | Maximal uniform substring length |
| 13 | [String Task](https://codeforces.com/problemset/problem/118/A) | CF 118A | Filtering and formatting transformation |
| 14 | [cAPS lOCK](https://codeforces.com/problemset/problem/131/A) | CF 131A | Rule-based string normalization |
| 15 | ★ [Move Brackets](https://codeforces.com/problemset/problem/1374/C) | CF 1374C | Bracket sequence balancing |
| 16 | ★ [Distinct Split](https://codeforces.com/problemset/problem/1791/D) | CF 1791D | Optimal two-part string partition |

---

## 1.4 Arrays, Sorting & Simple Searching [P2]

**Topics**: Linear scans, sorting, uniqueness, running aggregates, basic constructive arrangements, multi-array reasoning.

**Patterns**:
- Sorting often exposes structure immediately (duplicates become adjacent, extremes move to boundaries).
- Precomputing a running prefix value lets each step inspect everything seen so far in `O(1)`.

**Classical Questions**: Running max, unique elements, constructive permutations, sorting-based comparisons.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Bear and Big Brother](https://codeforces.com/problemset/problem/791/A) | CF 791A | Iterative threshold comparison |
| 2 | [Elephant](https://codeforces.com/problemset/problem/617/A) | CF 617A | Minimum fixed-step distance |
| 3 | [Next Round](https://codeforces.com/problemset/problem/158/A) | CF 158A | Rank-threshold counting |
| 4 | [Tram](https://codeforces.com/problemset/problem/116/A) | CF 116A | Running capacity peak |
| 5 | ★ [Increasing Array](https://cses.fi/problemset/task/1094) | CSES 1094 | Non-decreasing array adjustment |
| 6 | [Second Order Statistics](https://codeforces.com/problemset/problem/22/A) | CF 22A | Distinct order statistic |
| 7 | [Triangle](https://codeforces.com/problemset/problem/6/A) | CF 6A | Sorting for geometric validity |
| 8 | [Bogosort](https://codeforces.com/problemset/problem/1312/B) | CF 1312B | Constructive ordering constraint |
| 9 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | LC 217 | Uniqueness check via sort or set |
| 10 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | LC 88 | Two-array ordered merge |
| 11 | [Majority Element](https://leetcode.com/problems/majority-element/) | LC 169 | Dominant frequency element |
| 12 | ★ [Distinct Numbers](https://cses.fi/problemset/task/1621) | CSES 1621 | Fast uniqueness counting |
| 13 | ★ [Permutations](https://cses.fi/problemset/task/1070) | CSES 1070 | Adjacent-difference constructive |
| 14 | [Fence Painting](https://usaco.org/index.php?page=viewproblem2&cpid=567) | USACO Bronze | Clean 1D interval coverage |
| 15 | [Cow Gymnastics](https://usaco.org/index.php?page=viewproblem2&cpid=963) | USACO Bronze | Pairwise ordering consistency |
| 16 | ★ [Good Prefixes](https://codeforces.com/problemset/problem/1985/C) | CF 1985C | Running prefix dominance property |

---

## 1.5 Simulation & Ad-Hoc [P2]

**Topics**: Translating rules cleanly into state updates, small-grid simulation, matrix transformations, modular cycles.

**Patterns**:
- Write helper functions for repeated actions or grid movement (`dx[], dy[]`) instead of copy-pasting branches.
- When rules have small fixed limits (`<= 3` positions or `3x3` grids), direct simulation keeps bugs near zero.

**Classical Questions**: Grid simulation, matrix traversal/rotation, cyclic state stepping, modular loops.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Anton and Danik](https://codeforces.com/problemset/problem/734/A) | CF 734A | Tally comparison |
| 2 | [Drinks](https://codeforces.com/problemset/problem/200/B) | CF 200B | Precision arithmetic average |
| 3 | [Die Roll](https://codeforces.com/problemset/problem/9/A) | CF 9A | Exact fraction simplification |
| 4 | ★ [Buy a Shovel](https://codeforces.com/problemset/problem/732/A) | CF 732A | Last-digit modular repetition |
| 5 | [Minimal Square](https://codeforces.com/problemset/problem/1360/A) | CF 1360A | Rectangle packing geometry |
| 6 | [The Useless Toy](https://codeforces.com/problemset/problem/834/A) | CF 834A | Cyclic orientation tracking |
| 7 | [Robot Return to Origin](https://leetcode.com/problems/robot-return-to-origin/) | LC 657 | Net displacement tracking |
| 8 | [Bingo](https://atcoder.jp/contests/abc157/tasks/abc157_b) | AtCoder ABC157-B | Small matrix state checking |
| 9 | ★ [Take ABC 2](https://atcoder.jp/contests/abc447/tasks/abc447_d) | AtCoder ABC447-D | Subsequence matching simulation |
| 10 | [Shell Game](https://usaco.org/index.php?page=viewproblem2&cpid=891) | USACO Bronze | Multi-start small simulation |
| 11 | [King Escape](https://codeforces.com/problemset/problem/1033/A) | CF 1033A | Board region reachability |
| 12 | ★ [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/) | LC 54 | Boundary-shrinking traversal |
| 13 | [Rotate Image](https://leetcode.com/problems/rotate-image/) | LC 48 | In-place matrix index mapping |
| 14 | [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/) | LC 73 | In-place grid marking |

---

## 1.6 Intro to Greedy & Modern Contest Thinking [P3]

**Topics**: Local optimal choices, pairing extremes, sorting by cost/benefit, prefix unlock choices, clean modern CF Div.2 A/B & Div.3 C intuition.

**Patterns**:
- Test whether sorting the input lets you take the cheapest/largest choices first cleanly.
- Think from "what single resource bottleneck limits my answer?" before simulating choices.

**Classical Questions**: Pairing extremes, cost-ordered distribution, prefix-max unlocked steps, parity-constrained subarrays.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Young Physicist](https://codeforces.com/problemset/problem/69/A) | CF 69A | Multi-column balance check |
| 2 | [Nearly Lucky Number](https://codeforces.com/problemset/problem/110/A) | CF 110A | Digit-condition validation |
| 3 | [Cards](https://codeforces.com/problemset/problem/701/A) | CF 701A | Balanced element pairing |
| 4 | [Drinks Choosing](https://codeforces.com/problemset/problem/1195/A) | CF 1195A | Grouped pair allocation |
| 5 | [Minimum Varied Number](https://codeforces.com/problemset/problem/1714/C) | CF 1714C | Digit selection optimization |
| 6 | [Life of a Flower](https://codeforces.com/problemset/problem/1585/A) | CF 1585A | Sequential rule state machine |
| 7 | [Daisy Chains](https://usaco.org/index.php?page=viewproblem2&cpid=1060) | USACO Bronze | Subarray exact-mean check |
| 8 | [Lemonade Change](https://leetcode.com/problems/lemonade-change/) | LC 860 | Inventory greedy tracking |
| 9 | [Assign Cookies](https://leetcode.com/problems/assign-cookies/) | LC 455 | Sorted two-pointer matching |
| 10 | ★ [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | LC 121 | Single-transaction profit bound |
| 11 | ★ [Olya and Game with Arrays](https://codeforces.com/problemset/problem/1859/B) | CF 1859B | Cross-array extreme optimization |
| 12 | ★ [Helmets in Night Light](https://codeforces.com/problemset/problem/1876/A) | CF 1876A | Cost-ordered distribution |
| 13 | ★ [Quests](https://codeforces.com/problemset/problem/1914/C) | CF 1914C | Prefix progression tradeoff |
| 14 | [Eating Candies](https://codeforces.com/problemset/problem/1669/F) | CF 1669F | Two-ended prefix balancing |
| 15 | [Yarik and Array](https://codeforces.com/problemset/problem/1899/C) | CF 1899C | Restricted contiguous sum |

---

## 1.7 Basic Recursion [P3]

**Topics**: Call stack execution, base cases, breaking problems into self-similar subproblems, divide-and-conquer powers.

**Patterns**:
- Define the exact meaning of `solve(...)` and establish the smallest terminating base cases first.
- Repeated halving (`N -> N / 2`) turns linear work into `O(log N)`.

**Classical Questions**: Linear recurrences, binary exponentiation, Josephus recurrence, Tower of Hanoi.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [Power of Three](https://leetcode.com/problems/power-of-three/) | LC 326 | Iterative or recursive reduction |
| 2 | ★ [Fibonacci Number](https://leetcode.com/problems/fibonacci-number/) | LC 509 | Foundational recurrence |
| 3 | [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | LC 70 | Step-count recurrence |
| 4 | [Add Digits](https://leetcode.com/problems/add-digits/) | LC 258 | Repeated digit compression |
| 5 | ★ [Pow(x, n)](https://leetcode.com/problems/powx-n/) | LC 50 | Divide-and-conquer exponentiation |
| 6 | [Josephus Problem](https://www.geeksforgeeks.org/problems/josephus-problem/1) | GFG | Circular elimination recurrence |
| 7 | ★ [Tower of Hanoi](https://cses.fi/problemset/task/2165) | CSES 2165 | Recursive move construction |

---

## 1.8 Parity, Invariants & Pigeonhole [P4]

**Topics**: Checking what stays constant under valid operations, parity obstructions, existence proofs via Pigeonhole principle.

**Patterns**:
- When asked "can we ever reach target X?", look for a quantity that changes predictably (or never changes) per move.
- Look at small cases (`N = 1..5`) when trying to prove impossibility or spot necessary bounds.

**Classical Questions**: Reachability invariants, 1..N partitioning, pigeonhole bounds, modular separation.

| # | Problem | Source | Notes |
|---|---------|--------|-------|
| 1 | [CME](https://codeforces.com/problemset/problem/1223/A) | CF 1223A | Parity feasibility condition |
| 2 | [Two Frogs](https://codeforces.com/problemset/problem/2055/A) | CF 2055A | Game distance parity |
| 3 | [Game of Division](https://codeforces.com/problemset/problem/2040/A) | CF 2040A | Modular avoidance check |
| 4 | [Make it Beautiful](https://codeforces.com/problemset/problem/1783/A) | CF 1783A | Ordering constructive rearrangement |
| 5 | ★ [Coin Piles](https://cses.fi/problemset/task/1754) | CSES 1754 | Coupled-move feasibility |
| 6 | ★ [Two Sets](https://cses.fi/problemset/task/1092) | CSES 1092 | Partitioning consecutive integers |
| 7 | [Happy Number](https://leetcode.com/problems/happy-number/) | LC 202 | Process cycle detection |
| 8 | [Distribute Candies](https://leetcode.com/problems/distribute-candies/) | LC 575 | Pigeonhole cap bound |

---

### Tier 1 Summary

| Priority | Topics Covered |
|----------|---------------|
| [P1] | Basic I/O & Control Flow, Simple Math, Basic Strings |
| [P2] | Arrays & Sorting, Simulation & Ad-Hoc |
| [P3] | Intro to Greedy & Contest Thinking, Basic Recursion |
| [P4] | Parity, Invariants & Pigeonhole |

**Total problems in Tier 1: 103**

---

## Tier 1 Self-Audit & Checkpoint Test

### Part A: Quick Section Self-Audit
Check each box if you can implement it cleanly from scratch without looking up hints:
- [ ] **1.1** Avoid `int` overflow using `long long` and use fast I/O cleanly
- [ ] **1.2** Use integer ceil `(a + b - 1) / b` and handle `10^9`-scale formulas in `O(1)`
- [ ] **1.3** Split/track string character counts with fixed arrays of size 26
- [ ] **1.4** Combine sorting with running prefix checks cleanly
- [ ] **1.5** Translate multi-rule simulation/matrix steps cleanly with zero off-by-one bugs
- [ ] **1.6** Spot simple cost-ordering or extreme-pairing greedy arguments
- [ ] **1.7** Write clean recursive helper functions including `O(log N)` halving
- [ ] **1.8** Test parity / invariant obstructions on impossibility problems

> **Where to start?** If you can honestly check off a section and solve its `★` problems on your own, skip ahead and pick up at the earliest unchecked `[P1]`/`[P2]` topic.

### Part B: Blind Checkpoint Test (Timed Mini-Contest)
Try these **5 unseen, untagged** problems on your own in **~60 minutes** before looking at the mapping below:

| Test # | Problem | Source | Suggested Time |
|--------|---------|--------|----------------|
| 1 | [Halloumi Boxes](https://codeforces.com/problemset/problem/1903/A) | CF 1903A | 8 min |
| 2 | [Chemistry](https://codeforces.com/problemset/problem/1883/B) | CF 1883B | 10 min |
| 3 | [Ski Resort](https://codeforces.com/problemset/problem/1840/C) | CF 1840C | 12 min |
| 4 | [2D Traveling](https://codeforces.com/problemset/problem/1869/B) | CF 1869B | 15 min |
| 5 | [Negatives and Positives](https://codeforces.com/problemset/problem/1791/E) | CF 1791E | 15 min |

<details>
<summary>How to read your score &amp; where to jump in (open after trying)</summary>

- **4–5 / 5 solo AC within ~60 min:** Tier 1 is solid. Jump straight to **Tier 2** (just skim any unchecked `[P3]`/`[P4]` topics).
- **2–3 / 5 solo AC:** Start at the sections mapped to whichever problems tripped you up below.
- **0–1 / 5 solo AC:** Start cleanly from **Section 1.1**.

| Test # | Primary Sections Tested |
|--------|-------------------------|
| 1 | `1.4` Arrays & Sorting, `1.6` Greedy |
| 2 | `1.3` Strings, `1.8` Parity |
| 3 | `1.2` Math, `1.5` Contiguous Counting |
| 4 | `1.6` Greedy, `1.2` Manhattan Bounds |
| 5 | `1.8` Invariants, `1.6` Greedy |

</details>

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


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

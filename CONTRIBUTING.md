# Contributing to The Ultimate Competitive Programming Roadmap

First off, thank you for considering contributing to the roadmap! The community relies on eagle-eyed programmers like you to ensure this resource remains accurate, high-quality, and up-to-date.

## How Can I Contribute?

### Reporting Bugs & Broken Links
If you find a broken link, a problem that now requires a premium subscription, a non-English statement, or an incorrectly verified problem title:
1. Go to the **Issues** tab on GitHub.
2. Click **New Issue**.
3. Clearly state the exact Tier, Section, and Problem Number that has an issue.
4. If possible, suggest a free, English-language replacement problem from platforms like Codeforces, CSES, LeetCode (non-Premium), GeeksforGeeks, AtCoder, or Library Checker!

### Proposing Problem Replacements
If you believe a problem is misplaced (e.g., requires concepts far beyond its tier) or you have a significantly better pedagogical example for a topic:
1. Open an Issue outlining why the problem should be replaced.
2. If the maintainer approves, fork the repository, make the change in the corresponding `tier_*.md` file, and submit a **Pull Request**.
3. **Requirements**:
   - Every added problem must have an **English** statement and be **free to access** (no LeetCode Premium or region-locked `-lcci` links).
   - Do not duplicate a problem that already exists elsewhere in the roadmap.
   - After editing `tier_*.md`, run `python scripts/build_roadmap.py` (to rebuild `ultimate_roadmap.md` and sync counts) followed by `python scripts/verify_roadmap.py --online`.

## Submitting a Pull Request
1. Fork the project.
2. Create your feature branch (`git checkout -b fix/broken-link`).
3. Make your changes and run `python scripts/build_roadmap.py` and `python scripts/verify_roadmap.py`.
4. Commit your changes (`git commit -m 'Fix broken link for CSES 1650'`).
5. Push to the branch (`git push origin fix/broken-link`).
6. Open a Pull Request!

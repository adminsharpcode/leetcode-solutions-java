# LeetCode Multi-Week Auto-Submissions Guide (Weeks 4-14)

Maintain your daily 6-problem Java GitHub streak effortlessly either from the **Vercel One-Click Web Control Center** or from **Termux / Desktop CLI** via `./auto_submit.sh`.

---

## Option 1: Vercel One-Click Website (Any Device)

Open your deployed Vercel dashboard from desktop or phone:
1. The page **auto-updates live from GitHub** (`main` branch + `staging/manifest.json`) every time you open or refocus it.
2. Click **"Push Week X Day Y (6 Solutions)"** once to create all 6 sequential `feat(leetcode): solve ... in Java` commits directly on GitHub under `adminsharpcode`.
3. GitHub Actions (`sync-catalog.yml`) automatically refreshes `README.md`, `TRAVEL_GUIDE.md`, and `LeetCode-Solutions-Java.zip` in the background.

---

## Option 2: Termux / Desktop Zero-Friction CLI

Every day, simply run:

```bash
cd ~/leetcode-solutions-java
./auto_submit.sh
```

*(Alternatively: `./run_day.sh` or `python scripts/detector.py --run-next`)*

### Checking Multi-Week Status

```bash
./auto_submit.sh status
```

---

## Queued Multi-Week Syllabus (Weeks 4-14, 462 Problems Total)

- **Week 04**: Backtracking, Greedy, 2D DP, Shortest Paths & Heaps
- **Week 05**: Arrays, Matrix & Two Pointers
- **Week 06**: Strings, Parsing & Sliding Window
- **Week 07**: Linked Lists, Stacks & Monotonic Structures
- **Week 08**: Binary Trees, BST & N-ary Trees
- **Week 09**: Graphs, BFS, DFS & Union-Find
- **Week 10**: Binary Search, Sorting & Greedy
- **Week 11**: Dynamic Programming I (1D & Knapsack)
- **Week 12**: Dynamic Programming II (Grid, Game & Intervals)
- **Week 13**: Backtracking, Divide & Conquer & Bit Manipulation
- **Week 14**: Design, Data Structures & Geometry

---

## Manual Override (Optional)

```bash
./auto_submit.sh week05 1    # Run Week 5 Day 1 explicitly
./auto_submit.sh week04 2    # Run Week 4 Day 2 explicitly
```

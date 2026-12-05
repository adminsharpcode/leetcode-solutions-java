"""
update_readme_and_guide.py
Updates README.md catalog to all 95 current problems + documents the auto-detector,
updates TRAVEL_GUIDE.md for Week 2 (Days 1-7),
and recreates LeetCode-Solutions-Java.zip.
"""

import os
import re
import zipfile

ROOT = r"E:\LeetCode-Solutions-Java"

def parse_metadata(filepath):
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    # Extract Problem ID & Title
    prob_m = re.search(r"Problem:\s*(\d+)\.\s*([^\n\r]+)", content)
    if prob_m:
        pid = int(prob_m.group(1))
        title = prob_m.group(2).strip()
    else:
        fn = os.path.basename(filepath)
        m = re.search(r"LC(\d+)_([A-Za-z0-9]+)\.java", fn)
        pid = int(m.group(1)) if m else 0
        title = m.group(2) if m else fn

    # Extract Difficulty
    diff_m = re.search(r"Difficulty:\s*([^\n\r]+)", content)
    diff = diff_m.group(1).strip() if diff_m else "Medium"
    if "Easy" in diff:
        diff_badge = "🟢 Easy"
    elif "Hard" in diff:
        diff_badge = "🔴 Hard"
    else:
        diff_badge = "🟡 Medium"

    # Extract Category
    cat_m = re.search(r"Category:\s*([^\n\r]+)", content)
    cat = cat_m.group(1).strip() if cat_m else "Algorithms"

    # Extract Time & Space
    time_m = re.search(r"Time Complexity:\s*([^\n\r]+)", content)
    time_c = time_m.group(1).strip() if time_m else "O(N)"
    time_c = time_c.replace("O(", "$O(").replace(")", ")$") if not time_c.startswith("$") else time_c

    space_m = re.search(r"Space Complexity:\s*([^\n\r]+)", content)
    space_c = space_m.group(1).strip() if space_m else "O(1)"
    space_c = space_c.replace("O(", "$O(").replace(")", ")$") if not space_c.startswith("$") else space_c

    return {
        "id": pid,
        "title": title,
        "difficulty": diff_badge,
        "category": cat,
        "time": time_c,
        "space": space_c,
        "filename": os.path.basename(filepath)
    }

def update_readme():
    print("[*] Updating README.md...")
    java_files = [os.path.join(ROOT, f) for f in os.listdir(ROOT) if f.startswith("LC") and f.endswith(".java")]
    metadata_list = [parse_metadata(f) for f in java_files]
    metadata_list.sort(key=lambda x: x["id"])

    table_rows = []
    for i, item in enumerate(metadata_list, 1):
        idx_str = f"{i:02d}"
        table_rows.append(
            f"| {idx_str} | {item['id']} | {item['title']} | {item['difficulty']} | {item['category']} | {item['time']} | {item['space']} | [`{item['filename']}`](./{item['filename']}) |"
        )

    table_text = "\n".join(table_rows)

    readme_content = f"""# LeetCode Solutions in Java 🚀

A curated collection of **{len(metadata_list)} comprehensive, production-grade Java solutions** to top LeetCode algorithm and data structure problems. Each solution includes problem statement references, algorithmic breakdowns, Big-O time and space complexity analyses, and self-contained executable `main()` test cases.

---

## ⚡ Intelligent Auto-Detector & Mobile Submissions Runner

This repository includes an autonomous **Auto-Detector & Daily Submissions Engine** designed for seamless contribution streaks from Android (Termux) or any desktop environment.

### 📱 One-Command Daily Automation
```bash
./auto_submit.sh
# or: ./run_day.sh
```
- **Self-Detecting**: Scans repository history and automatically detects which problems have already been uploaded and which day is pending.
- **Sequential Commits**: Submits the 6 daily problems sequentially with formatted commit messages (`feat(leetcode): solve LCxxxx ...`).
- **Crash-Safe & Idempotent**: Resumes seamlessly if interrupted without duplicating commits.
- **Zero Configuration Needed**: Run once per day while on mobile/travel and it handles the rest!

To check current progress without submitting:
```bash
./run_day.sh status
```

---

## 📋 Problem Catalog ({len(metadata_list)} Solutions)

| # | Problem ID | Title | Difficulty | Category / Pattern | Time Complexity | Space Complexity | Solution File |
|---|---|---|---|---|---|---|---|
{table_text}

---

## 🛠 Compilation & Execution

Each Java file is completely standalone and includes its own `main` test runner.

```bash
# Compile any single solution
javac LC0001_TwoSum.java

# Run test cases
java LC0001_TwoSum
```

To compile all files at once:
```bash
javac *.java
```
"""

    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme_content)
    print(f"[+] README.md updated with {len(metadata_list)} cataloged problems.")

def update_travel_guide():
    print("[*] Updating TRAVEL_GUIDE.md...")
    guide_content = """# 📱 Termux LeetCode Auto-Submissions Guide (Week 4)

This guide allows you to maintain your GitHub contribution streak effortlessly using Termux on your Android device while traveling.

With the **Auto-Detector Engine**, you do **not** need to manually check what is uploaded or keep track of which day you are on. Just run one single command each day!

---

## ⚡ Quick Daily Routine (Zero Friction)

Every day, simply open Termux and run:

```bash
cd ~/leetcode-solutions-java
./auto_submit.sh
```

*(Alternatively: `./run_day.sh`)*

### What the Auto-Detector Does:
1. **Scans Repository**: Detects all problems currently merged and pushed to GitHub.
2. **Finds Next Batch**: Analyzes `staging/day1` through `staging/day7` and finds the next pending day.
3. **Sequential Commits**: Copies each problem into the root directory and creates individual Git commits with clean commit messages.
4. **Pushes to GitHub**: Automatically pushes your 6 contributions for the day.
5. **Prints Summary**: Displays your active streak and remaining queued problems.

---

## 🔍 Checking Status

If you ever want to see what has been submitted vs what is pending without running commits:

```bash
./run_day.sh status
```

---

## 📅 Week 4 Catalog Breakdown (42 Brand New Java Solutions)

### 🟢 Day 1: Backtracking & Permutations / N-Queens
- `LC0037_SudokuSolver.java` (Hard) — Recursive Constraint Backtracking
- `LC0047_PermutationsII.java` (Medium) — Sorted Deduplicated Permutations
- `LC0051_NQueens.java` (Hard) — Diagonal Bit/Boolean Backtracking
- `LC0052_NQueensII.java` (Hard) — N-Queens Configuration Counting
- `LC0093_RestoreIPAddresses.java` (Medium) — 4-Octet Segmented Backtracking
- `LC0131_PalindromePartitioning.java` (Medium) — Palindrome Prefix DFS Partitioning

### 🟢 Day 2: Greedy & Intervals / Partitioning
- `LC0252_MeetingRooms.java` (Easy) — Interval Sort Overlap Check
- `LC0253_MeetingRoomsII.java` (Medium) — Sort Start + Min-Heap End Times
- `LC0452_MinArrowsBurstBalloons.java` (Medium) — Right-Endpoint Greedy Scheduling
- `LC0621_TaskScheduler.java` (Medium) — Max-Frequency Cooldown Frame Formula
- `LC0763_PartitionLabels.java` (Medium) — Last-Occurrence Greedy Intervals
- `LC0846_HandOfStraights.java` (Medium) — Sorted `TreeMap` Consecutive Grouping

### 🟢 Day 3: Dynamic Programming (Knapsack, Paths & Strings)
- `LC0010_RegularExpressionMatching.java` (Hard) — 2D Regex DP (`.` and `*`)
- `LC0044_WildcardMatching.java` (Hard) — 2D Wildcard DP (`?` and `*`)
- `LC0221_MaximalSquare.java` (Medium) — 2D Square Side-Length DP
- `LC0494_TargetSum.java` (Medium) — Subset-Sum Knapsack Reduction DP
- `LC0746_MinCostClimbingStairs.java` (Easy) — Constant-Space Fibonacci DP
- `LC1143_LongestCommonSubsequence.java` (Medium) — Classic 2D String LCS DP

### 🟢 Day 4: Graphs — Shortest Paths & Minimum Spanning Tree
- `LC0684_RedundantConnection.java` (Medium) — Disjoint Set Union Cycle Detection
- `LC0743_NetworkDelayTime.java` (Medium) — Dijkstra Weighted Shortest Path
- `LC0787_CheapestFlightsWithinKStops.java` (Medium) — Bellman-Ford `k+1` Round Relaxation
- `LC0994_RottingOranges.java` (Medium) — Multi-Source Grid BFS
- `LC1091_ShortestPathBinaryMatrix.java` (Medium) — 8-Directional Shortest Path BFS
- `LC1584_MinCostConnectAllPoints.java` (Medium) — Dense-Graph Prim's MST

### 🟢 Day 5: Heaps, Priority Queues & Design
- `LC0264_UglyNumberII.java` (Medium) — Three-Pointer Prime Multiple DP
- `LC0355_DesignTwitter.java` (Medium) — Per-User Tweet Stream + K-Way Heap Merge
- `LC0502_IPO.java` (Hard) — Capital-Sorted Two-Stage Greedy Max-Heap
- `LC0692_TopKFrequentWords.java` (Medium) — Size-K Min-Heap Lexicographical Tiebreak
- `LC0703_KthLargestElementInStream.java` (Easy) — Size-K Streaming Min-Heap
- `LC0973_KClosestPointsToOrigin.java` (Medium) — Size-K Distance Max-Heap

### 🟢 Day 6: Binary Search, Math & Prefix Sums
- `LC0007_ReverseInteger.java` (Medium) — 32-Bit Signed Overflow Guarded Reversal
- `LC0009_PalindromeNumber.java` (Easy) — Half-Digit Numeric Reversal
- `LC0050_PowXN.java` (Medium) — Iterative Binary Exponentiation
- `LC0204_CountPrimes.java` (Medium) — Sieve of Eratosthenes
- `LC0525_ContiguousArray.java` (Medium) — Normalized Prefix Sum Earliest-Index Map
- `LC0560_SubarraySumEqualsK.java` (Medium) — Prefix Sum Frequency `HashMap`

### 🟢 Day 7: Trees, BST & Traversals
- `LC0114_FlattenBinaryTreeToLinkedList.java` (Medium) — Morris O(1)-Space Tree Rewiring
- `LC0116_PopulatingNextRightPointers.java` (Medium) — Level-Order Next Pointer Chaining
- `LC0144_BinaryTreePreorderTraversal.java` (Easy) — Iterative Stack Preorder Traversal
- `LC0145_BinaryTreePostorderTraversal.java` (Easy) — Modified Stack Postorder Traversal
- `LC0235_LowestCommonAncestorBST.java` (Medium) — Iterative BST Split Point Descent
- `LC0617_MergeTwoBinaryTrees.java` (Easy) — Dual-Tree Recursive Overlay DFS

---

## 🛠 Manual Override (Optional)

If you ever want to force-run a specific day:
```bash
./run_day.sh 1    # Force Day 1
./run_day.sh 2    # Force Day 2
# ... etc.
```

Happy submitting and enjoy your travels!
"""
    with open(os.path.join(ROOT, "TRAVEL_GUIDE.md"), "w", encoding="utf-8") as f:
        f.write(guide_content)
    print("[+] TRAVEL_GUIDE.md updated.")

def package_zip():
    print("[*] Creating LeetCode-Solutions-Java.zip...")
    zip_path = os.path.join(ROOT, "LeetCode-Solutions-Java.zip")
    if os.path.exists(zip_path):
        os.remove(zip_path)

    # Files and folders to include
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(ROOT):
            # Skip .git and __pycache__
            if ".git" in root or "__pycache__" in root or "node_modules" in root:
                continue
            for file in files:
                if file.endswith(".zip") or file.endswith(".class"):
                    continue
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, ROOT)
                zf.write(full_path, rel_path)
    print(f"[+] Zip package created successfully: {zip_path}")

if __name__ == "__main__":
    update_readme()
    update_travel_guide()
    package_zip()

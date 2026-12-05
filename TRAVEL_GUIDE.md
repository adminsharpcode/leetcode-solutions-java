# 📱 Termux LeetCode Auto-Submissions Guide (Week 4)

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

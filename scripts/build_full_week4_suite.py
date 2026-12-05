"""
build_full_week4_suite.py
Complete generator for Week 4 (42 LeetCode Java problems across 7 days)
+ Intelligent Auto-Detector & Runner scripts.
All 42 problems are strictly non-overlapping with the existing 179-problem catalog.
"""

import os
import re
import shutil
import sys

ROOT = r"E:\LeetCode-Solutions-Java"

PROBLEMS = {
    # -------------------------------------------------------------
    # Day 1: Backtracking & Permutations / N-Queens
    # -------------------------------------------------------------
    1: [
        ("LC0037_SudokuSolver.java", "LC0037 Sudoku Solver", """import java.util.*;

/**
 * Problem: 37. Sudoku Solver
 * Difficulty: Hard
 * Category: Array, Hash Table, Backtracking, Matrix
 *
 * Algorithm:
 * Recursive backtracking across empty '.' cells with row, column, and 3x3 box validity checks.
 * Place digits '1'..'9' incrementally and backtrack on constraint conflicts.
 *
 * Time Complexity: O(9^M)
 * Space Complexity: O(M)
 */
public class LC0037_SudokuSolver {

    public void solveSudoku(char[][] board) {
        solve(board);
    }

    private boolean solve(char[][] board) {
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                if (board[r][c] == '.') {
                    for (char d = '1'; d <= '9'; d++) {
                        if (isValid(board, r, c, d)) {
                            board[r][c] = d;
                            if (solve(board)) return true;
                            board[r][c] = '.';
                        }
                    }
                    return false;
                }
            }
        }
        return true;
    }

    private boolean isValid(char[][] board, int r, int c, char d) {
        int boxRow = 3 * (r / 3), boxCol = 3 * (c / 3);
        for (int i = 0; i < 9; i++) {
            if (board[r][i] == d || board[i][c] == d) return false;
            if (board[boxRow + i / 3][boxCol + i % 3] == d) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0037_SudokuSolver sol = new LC0037_SudokuSolver();
        char[][] board = {
            {'5','3','.','.','7','.','.','.','.'},
            {'6','.','.','1','9','5','.','.','.'},
            {'.','9','8','.','.','.','.','6','.'},
            {'8','.','.','.','6','.','.','.','3'},
            {'4','.','.','8','.','3','.','.','1'},
            {'7','.','.','.','2','.','.','.','6'},
            {'.','6','.','.','.','.','2','8','.'},
            {'.','.','.','4','1','9','.','.','5'},
            {'.','.','.','.','8','.','.','7','9'}
        };
        sol.solveSudoku(board);
        System.out.println("Top-left solved row: " + Arrays.toString(board[0]));
    }
}
"""),
        ("LC0047_PermutationsII.java", "LC0047 Permutations II", """import java.util.*;

/**
 * Problem: 47. Permutations II
 * Difficulty: Medium
 * Category: Array, Backtracking, Sorting
 *
 * Algorithm:
 * Sort nums first so identical elements become adjacent.
 * Backtrack with a boolean used array, skipping duplicate branches when nums[i] == nums[i-1] && !used[i-1].
 *
 * Time Complexity: O(N * N!)
 * Space Complexity: O(N)
 */
public class LC0047_PermutationsII {

    public List<List<Integer>> permuteUnique(int[] nums) {
        List<List<Integer>> res = new ArrayList<>();
        Arrays.sort(nums);
        backtrack(nums, new boolean[nums.length], new ArrayList<>(), res);
        return res;
    }

    private void backtrack(int[] nums, boolean[] used, List<Integer> cur, List<List<Integer>> res) {
        if (cur.size() == nums.length) {
            res.add(new ArrayList<>(cur));
            return;
        }
        for (int i = 0; i < nums.length; i++) {
            if (used[i]) continue;
            if (i > 0 && nums[i] == nums[i - 1] && !used[i - 1]) continue;
            used[i] = true;
            cur.add(nums[i]);
            backtrack(nums, used, cur, res);
            cur.remove(cur.size() - 1);
            used[i] = false;
        }
    }

    public static void main(String[] args) {
        LC0047_PermutationsII sol = new LC0047_PermutationsII();
        System.out.println(sol.permuteUnique(new int[]{1, 1, 2}));
    }
}
"""),
        ("LC0051_NQueens.java", "LC0051 N-Queens", """import java.util.*;

/**
 * Problem: 51. N-Queens
 * Difficulty: Hard
 * Category: Array, Backtracking
 *
 * Algorithm:
 * Place one queen per row while tracking attacked columns, main diagonals, and anti-diagonals in O(1).
 * Construct string boards upon reaching row n.
 *
 * Time Complexity: O(N!)
 * Space Complexity: O(N^2)
 */
public class LC0051_NQueens {

    public List<List<String>> solveNQueens(int n) {
        List<List<String>> res = new ArrayList<>();
        char[][] board = new char[n][n];
        for (char[] row : board) Arrays.fill(row, '.');

        boolean[] cols = new boolean[n];
        boolean[] diag1 = new boolean[2 * n];
        boolean[] diag2 = new boolean[2 * n];

        backtrack(0, n, board, cols, diag1, diag2, res);
        return res;
    }

    private void backtrack(int r, int n, char[][] board, boolean[] cols, boolean[] diag1, boolean[] diag2, List<List<String>> res) {
        if (r == n) {
            List<String> snapshot = new ArrayList<>();
            for (char[] row : board) snapshot.add(new String(row));
            res.add(snapshot);
            return;
        }
        for (int c = 0; c < n; c++) {
            int d1 = r - c + n, d2 = r + c;
            if (cols[c] || diag1[d1] || diag2[d2]) continue;
            cols[c] = diag1[d1] = diag2[d2] = true;
            board[r][c] = 'Q';
            backtrack(r + 1, n, board, cols, diag1, diag2, res);
            board[r][c] = '.';
            cols[c] = diag1[d1] = diag2[d2] = false;
        }
    }

    public static void main(String[] args) {
        LC0051_NQueens sol = new LC0051_NQueens();
        System.out.println("4-Queens solutions: " + sol.solveNQueens(4).size()); // 2
    }
}
"""),
        ("LC0052_NQueensII.java", "LC0052 N-Queens II", """/**
 * Problem: 52. N-Queens II
 * Difficulty: Hard
 * Category: Backtracking
 *
 * Algorithm:
 * Bitmask or boolean-array backtracking row by row to count valid N-Queens configurations without allocating boards.
 *
 * Time Complexity: O(N!)
 * Space Complexity: O(N)
 */
public class LC0052_NQueensII {

    private int count = 0;

    public int totalNQueens(int n) {
        count = 0;
        dfs(0, n, new boolean[n], new boolean[2 * n], new boolean[2 * n]);
        return count;
    }

    private void dfs(int r, int n, boolean[] cols, boolean[] d1, boolean[] d2) {
        if (r == n) {
            count++;
            return;
        }
        for (int c = 0; c < n; c++) {
            int idx1 = r - c + n, idx2 = r + c;
            if (cols[c] || d1[idx1] || d2[idx2]) continue;
            cols[c] = d1[idx1] = d2[idx2] = true;
            dfs(r + 1, n, cols, d1, d2);
            cols[c] = d1[idx1] = d2[idx2] = false;
        }
    }

    public static void main(String[] args) {
        LC0052_NQueensII sol = new LC0052_NQueensII();
        System.out.println("Total 4-Queens: " + sol.totalNQueens(4)); // 2
        System.out.println("Total 8-Queens: " + sol.totalNQueens(8)); // 92
    }
}
"""),
        ("LC0093_RestoreIPAddresses.java", "LC0093 Restore IP Addresses", """import java.util.*;

/**
 * Problem: 93. Restore IP Addresses
 * Difficulty: Medium
 * Category: String, Backtracking
 *
 * Algorithm:
 * Backtrack across 4 segments of length 1..3.
 * Prune segments with leading zeros or numeric values exceeding 255.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0093_RestoreIPAddresses {

    public List<String> restoreIpAddresses(String s) {
        List<String> res = new ArrayList<>();
        if (s.length() < 4 || s.length() > 12) return res;
        backtrack(s, 0, 0, new StringBuilder(), res);
        return res;
    }

    private void backtrack(String s, int idx, int parts, StringBuilder path, List<String> res) {
        if (parts == 4) {
            if (idx == s.length()) res.add(path.toString());
            return;
        }
        int savedLen = path.length();
        for (int len = 1; len <= 3 && idx + len <= s.length(); len++) {
            String seg = s.substring(idx, idx + len);
            if ((seg.length() > 1 && seg.charAt(0) == '0') || Integer.parseInt(seg) > 255) continue;
            if (parts > 0) path.append('.');
            path.append(seg);
            backtrack(s, idx + len, parts + 1, path, res);
            path.setLength(savedLen);
        }
    }

    public static void main(String[] args) {
        LC0093_RestoreIPAddresses sol = new LC0093_RestoreIPAddresses();
        System.out.println(sol.restoreIpAddresses("25525511135"));
    }
}
"""),
        ("LC0131_PalindromePartitioning.java", "LC0131 Palindrome Partitioning", """import java.util.*;

/**
 * Problem: 131. Palindrome Partitioning
 * Difficulty: Medium
 * Category: String, Dynamic Programming, Backtracking
 *
 * Algorithm:
 * DFS backtracking from index start; explore all end >= start where s[start..end] is a palindrome.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0131_PalindromePartitioning {

    public List<List<String>> partition(String s) {
        List<List<String>> res = new ArrayList<>();
        backtrack(s, 0, new ArrayList<>(), res);
        return res;
    }

    private void backtrack(String s, int start, List<String> cur, List<List<String>> res) {
        if (start == s.length()) {
            res.add(new ArrayList<>(cur));
            return;
        }
        for (int end = start; end < s.length(); end++) {
            if (isPalin(s, start, end)) {
                cur.add(s.substring(start, end + 1));
                backtrack(s, end + 1, cur, res);
                cur.remove(cur.size() - 1);
            }
        }
    }

    private boolean isPalin(String s, int l, int r) {
        while (l < r) if (s.charAt(l++) != s.charAt(r--)) return false;
        return true;
    }

    public static void main(String[] args) {
        LC0131_PalindromePartitioning sol = new LC0131_PalindromePartitioning();
        System.out.println(sol.partition("aab"));
    }
}
""")
    ],

    # -------------------------------------------------------------
    # Day 2: Greedy & Intervals / Partitioning
    # -------------------------------------------------------------
    2: [
        ("LC0252_MeetingRooms.java", "LC0252 Meeting Rooms", """import java.util.*;

/**
 * Problem: 252. Meeting Rooms
 * Difficulty: Easy
 * Category: Array, Sorting
 *
 * Algorithm:
 * Sort intervals by start time ascending.
 * Verify every consecutive pair satisfies intervals[i][0] >= intervals[i-1][1].
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0252_MeetingRooms {

    public boolean canAttendMeetings(int[][] intervals) {
        Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
        for (int i = 1; i < intervals.length; i++) {
            if (intervals[i][0] < intervals[i - 1][1]) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0252_MeetingRooms sol = new LC0252_MeetingRooms();
        System.out.println(sol.canAttendMeetings(new int[][]{{0,30},{5,10},{15,20}})); // false
        System.out.println(sol.canAttendMeetings(new int[][]{{7,10},{2,4}}));        // true
    }
}
"""),
        ("LC0253_MeetingRoomsII.java", "LC0253 Meeting Rooms II", """import java.util.*;

/**
 * Problem: 253. Meeting Rooms II
 * Difficulty: Medium
 * Category: Array, Two Pointers, Greedy, Sorting, Heap
 *
 * Algorithm:
 * Sort intervals by start time. Use a min-heap storing meeting end times.
 * Reuse earliest finishing room if end <= next start; heap size equals minimum rooms needed.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0253_MeetingRoomsII {

    public int minMeetingRooms(int[][] intervals) {
        if (intervals.length == 0) return 0;
        Arrays.sort(intervals, Comparator.comparingInt(a -> a[0]));
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();

        for (int[] iv : intervals) {
            if (!minHeap.isEmpty() && minHeap.peek() <= iv[0]) {
                minHeap.poll();
            }
            minHeap.offer(iv[1]);
        }
        return minHeap.size();
    }

    public static void main(String[] args) {
        LC0253_MeetingRoomsII sol = new LC0253_MeetingRoomsII();
        System.out.println(sol.minMeetingRooms(new int[][]{{0,30},{5,10},{15,20}})); // 2
    }
}
"""),
        ("LC0452_MinArrowsBurstBalloons.java", "LC0452 Minimum Number of Arrows to Burst Balloons", """import java.util.*;

/**
 * Problem: 452. Minimum Number of Arrows to Burst Balloons
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort intervals by right endpoint using Integer.compare to avoid integer subtraction overflow.
 * Shoot greedily at current end; increment arrows only when next start > current arrow position.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0452_MinArrowsBurstBalloons {

    public int findMinArrowShots(int[][] points) {
        if (points.length == 0) return 0;
        Arrays.sort(points, (a, b) -> Integer.compare(a[1], b[1]));

        int arrows = 1;
        int arrowPos = points[0][1];
        for (int i = 1; i < points.length; i++) {
            if (points[i][0] > arrowPos) {
                arrows++;
                arrowPos = points[i][1];
            }
        }
        return arrows;
    }

    public static void main(String[] args) {
        LC0452_MinArrowsBurstBalloons sol = new LC0452_MinArrowsBurstBalloons();
        System.out.println(sol.findMinArrowShots(new int[][]{{10,16},{2,8},{1,6},{7,12}})); // 2
    }
}
"""),
        ("LC0621_TaskScheduler.java", "LC0621 Task Scheduler", """/**
 * Problem: 621. Task Scheduler
 * Difficulty: Medium
 * Category: Array, Hash Table, Greedy, Sorting, Heap, Counting
 *
 * Algorithm:
 * Compute max frequency maxF and count of tasks tied at maxF.
 * Minimum slots needed = max(tasks.length, (maxF - 1) * (n + 1) + countMax).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0621_TaskScheduler {

    public int leastInterval(char[] tasks, int n) {
        int[] freq = new int[26];
        int maxFreq = 0;
        for (char t : tasks) {
            maxFreq = Math.max(maxFreq, ++freq[t - 'A']);
        }
        int maxCount = 0;
        for (int f : freq) {
            if (f == maxFreq) maxCount++;
        }
        int frameLen = (maxFreq - 1) * (n + 1) + maxCount;
        return Math.max(tasks.length, frameLen);
    }

    public static void main(String[] args) {
        LC0621_TaskScheduler sol = new LC0621_TaskScheduler();
        System.out.println(sol.leastInterval(new char[]{'A','A','A','B','B','B'}, 2)); // 8
    }
}
"""),
        ("LC0763_PartitionLabels.java", "LC0763 Partition Labels", """import java.util.*;

/**
 * Problem: 763. Partition Labels
 * Difficulty: Medium
 * Category: Hash Table, Two Pointers, String, Greedy
 *
 * Algorithm:
 * Precompute last index of every character.
 * Scan string expanding partition end = max(end, last[c]); emit partition whenever i == end.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0763_PartitionLabels {

    public List<Integer> partitionLabels(String s) {
        int[] last = new int[26];
        for (int i = 0; i < s.length(); i++) {
            last[s.charAt(i) - 'a'] = i;
        }
        List<Integer> res = new ArrayList<>();
        int start = 0, end = 0;
        for (int i = 0; i < s.length(); i++) {
            end = Math.max(end, last[s.charAt(i) - 'a']);
            if (i == end) {
                res.add(end - start + 1);
                start = end + 1;
            }
        }
        return res;
    }

    public static void main(String[] args) {
        LC0763_PartitionLabels sol = new LC0763_PartitionLabels();
        System.out.println(sol.partitionLabels("ababcbacadefegdehijhklij")); // [9, 7, 8]
    }
}
"""),
        ("LC0846_HandOfStraights.java", "LC0846 Hand of Straights", """import java.util.*;

/**
 * Problem: 846. Hand of Straights
 * Difficulty: Medium
 * Category: Array, Hash Table, Greedy, Sorting
 *
 * Algorithm:
 * Count card frequencies in a sorted TreeMap.
 * Repeatedly start a consecutive run of length groupSize from the smallest available card.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0846_HandOfStraights {

    public boolean isNStraightHand(int[] hand, int groupSize) {
        if (hand.length % groupSize != 0) return false;
        TreeMap<Integer, Integer> counts = new TreeMap<>();
        for (int card : hand) counts.merge(card, 1, Integer::sum);

        while (!counts.isEmpty()) {
            int first = counts.firstKey();
            for (int card = first; card < first + groupSize; card++) {
                Integer c = counts.get(card);
                if (c == null) return false;
                if (c == 1) counts.remove(card);
                else counts.put(card, c - 1);
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0846_HandOfStraights sol = new LC0846_HandOfStraights();
        System.out.println(sol.isNStraightHand(new int[]{1,2,3,6,2,3,4,7,8}, 3)); // true
    }
}
""")
    ],

    # -------------------------------------------------------------
    # Day 3: Dynamic Programming (Knapsack, Paths & Strings)
    # -------------------------------------------------------------
    3: [
        ("LC0010_RegularExpressionMatching.java", "LC0010 Regular Expression Matching", """/**
 * Problem: 10. Regular Expression Matching
 * Difficulty: Hard
 * Category: String, Dynamic Programming, Recursion
 *
 * Algorithm:
 * 2D DP where dp[i][j] matches s[0..i-1] against p[0..j-1].
 * Handle '*' as zero occurrences (dp[i][j-2]) or one-plus match when preceding char matches s[i-1].
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0010_RegularExpressionMatching {

    public boolean isMatch(String s, String p) {
        int m = s.length(), n = p.length();
        boolean[][] dp = new boolean[m + 1][n + 1];
        dp[0][0] = true;

        for (int j = 2; j <= n; j++) {
            if (p.charAt(j - 1) == '*') dp[0][j] = dp[0][j - 2];
        }

        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                char pc = p.charAt(j - 1);
                if (pc == '.' || pc == s.charAt(i - 1)) {
                    dp[i][j] = dp[i - 1][j - 1];
                } else if (pc == '*') {
                    dp[i][j] = dp[i][j - 2];
                    char prev = p.charAt(j - 2);
                    if (prev == '.' || prev == s.charAt(i - 1)) {
                        dp[i][j] |= dp[i - 1][j];
                    }
                }
            }
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        LC0010_RegularExpressionMatching sol = new LC0010_RegularExpressionMatching();
        System.out.println(sol.isMatch("aab", "c*a*b")); // true
    }
}
"""),
        ("LC0044_WildcardMatching.java", "LC0044 Wildcard Matching", """/**
 * Problem: 44. Wildcard Matching
 * Difficulty: Hard
 * Category: String, Dynamic Programming, Greedy
 *
 * Algorithm:
 * 2D DP matching '?' to any single character and '*' to empty (dp[i][j-1]) or >= 1 char (dp[i-1][j]).
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0044_WildcardMatching {

    public boolean isMatch(String s, String p) {
        int m = s.length(), n = p.length();
        boolean[][] dp = new boolean[m + 1][n + 1];
        dp[0][0] = true;

        for (int j = 1; j <= n; j++) {
            if (p.charAt(j - 1) == '*') dp[0][j] = dp[0][j - 1];
        }

        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                char pc = p.charAt(j - 1);
                if (pc == '?' || pc == s.charAt(i - 1)) {
                    dp[i][j] = dp[i - 1][j - 1];
                } else if (pc == '*') {
                    dp[i][j] = dp[i][j - 1] || dp[i - 1][j];
                }
            }
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        LC0044_WildcardMatching sol = new LC0044_WildcardMatching();
        System.out.println(sol.isMatch("adceb", "*a*b")); // true
    }
}
"""),
        ("LC0221_MaximalSquare.java", "LC0221 Maximal Square", """/**
 * Problem: 221. Maximal Square
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * dp[i][j] = side length of largest all-'1' square ending at bottom-right (i-1, j-1).
 * Transition: dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]).
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0221_MaximalSquare {

    public int maximalSquare(char[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        int[][] dp = new int[m + 1][n + 1];
        int maxSide = 0;

        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (matrix[i - 1][j - 1] == '1') {
                    dp[i][j] = 1 + Math.min(dp[i - 1][j - 1], Math.min(dp[i - 1][j], dp[i][j - 1]));
                    maxSide = Math.max(maxSide, dp[i][j]);
                }
            }
        }
        return maxSide * maxSide;
    }

    public static void main(String[] args) {
        LC0221_MaximalSquare sol = new LC0221_MaximalSquare();
        char[][] mat = {
            {'1','0','1','0','0'},
            {'1','0','1','1','1'},
            {'1','1','1','1','1'},
            {'1','0','0','1','0'}
        };
        System.out.println(sol.maximalSquare(mat)); // 4
    }
}
"""),
        ("LC0494_TargetSum.java", "LC0494 Target Sum", """/**
 * Problem: 494. Target Sum
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Backtracking
 *
 * Algorithm:
 * Partition array into positive subset P and negative subset N: P - N = target and P + N = sum.
 * Reduces to 0/1 Knapsack counting subsets summing to (sum + target) / 2.
 *
 * Time Complexity: O(N * Sum)
 * Space Complexity: O(Sum)
 */
public class LC0494_TargetSum {

    public int findTargetSumWays(int[] nums, int target) {
        int sum = 0;
        for (int n : nums) sum += n;
        if (Math.abs(target) > sum || (sum + target) % 2 != 0) return 0;

        int posTarget = (sum + target) / 2;
        int[] dp = new int[posTarget + 1];
        dp[0] = 1;

        for (int num : nums) {
            for (int s = posTarget; s >= num; s--) {
                dp[s] += dp[s - num];
            }
        }
        return dp[posTarget];
    }

    public static void main(String[] args) {
        LC0494_TargetSum sol = new LC0494_TargetSum();
        System.out.println(sol.findTargetSumWays(new int[]{1, 1, 1, 1, 1}, 3)); // 5
    }
}
"""),
        ("LC0746_MinCostClimbingStairs.java", "LC0746 Min Cost Climbing Stairs", """/**
 * Problem: 746. Min Cost Climbing Stairs
 * Difficulty: Easy
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Bottom-up Fibonacci DP tracking cost to step past index n-1 in O(1) space.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0746_MinCostClimbingStairs {

    public int minCostClimbingStairs(int[] cost) {
        int prev2 = 0, prev1 = 0;
        for (int i = 2; i <= cost.length; i++) {
            int cur = Math.min(prev1 + cost[i - 1], prev2 + cost[i - 2]);
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;
    }

    public static void main(String[] args) {
        LC0746_MinCostClimbingStairs sol = new LC0746_MinCostClimbingStairs();
        System.out.println(sol.minCostClimbingStairs(new int[]{1,100,1,1,1,100,1,1,100,1})); // 6
    }
}
"""),
        ("LC1143_LongestCommonSubsequence.java", "LC1143 Longest Common Subsequence", """/**
 * Problem: 1143. Longest Common Subsequence
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Classic 2D DP comparing characters of text1 and text2.
 * Match extends diagonal dp[i-1][j-1] + 1; mismatch takes max(dp[i-1][j], dp[i][j-1]).
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1143_LongestCommonSubsequence {

    public int longestCommonSubsequence(String text1, String text2) {
        int m = text1.length(), n = text2.length();
        int[][] dp = new int[m + 1][n + 1];

        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (text1.charAt(i - 1) == text2.charAt(j - 1)) {
                    dp[i][j] = dp[i - 1][j - 1] + 1;
                } else {
                    dp[i][j] = Math.max(dp[i - 1][j], dp[i][j - 1]);
                }
            }
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        LC1143_LongestCommonSubsequence sol = new LC1143_LongestCommonSubsequence();
        System.out.println(sol.longestCommonSubsequence("abcde", "ace")); // 3
    }
}
""")
    ],

    # -------------------------------------------------------------
    # Day 4: Graphs - Shortest Paths & Minimum Spanning Tree
    # -------------------------------------------------------------
    4: [
        ("LC0684_RedundantConnection.java", "LC0684 Redundant Connection", """import java.util.*;

/**
 * Problem: 684. Redundant Connection
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Union Find, Graph
 *
 * Algorithm:
 * Disjoint Set Union with path compression.
 * The first edge whose endpoints already share a root closes the unique cycle.
 *
 * Time Complexity: O(N * alphaN)
 * Space Complexity: O(N)
 */
public class LC0684_RedundantConnection {

    private int[] parent;

    public int[] findRedundantConnection(int[][] edges) {
        int n = edges.length;
        parent = new int[n + 1];
        for (int i = 1; i <= n; i++) parent[i] = i;

        for (int[] e : edges) {
            int ra = find(e[0]), rb = find(e[1]);
            if (ra == rb) return e;
            parent[ra] = rb;
        }
        return new int[0];
    }

    private int find(int x) {
        if (parent[x] != x) parent[x] = find(parent[x]);
        return parent[x];
    }

    public static void main(String[] args) {
        LC0684_RedundantConnection sol = new LC0684_RedundantConnection();
        System.out.println(Arrays.toString(sol.findRedundantConnection(new int[][]{{1,2},{1,3},{2,3}}))); // [2, 3]
    }
}
"""),
        ("LC0743_NetworkDelayTime.java", "LC0743 Network Delay Time", """import java.util.*;

/**
 * Problem: 743. Network Delay Time
 * Difficulty: Medium
 * Category: Depth-First Search, Breadth-First Search, Graph, Heap, Shortest Path
 *
 * Algorithm:
 * Single-source Dijkstra shortest path from node k over weighted directed adjacency lists.
 * Answer is max distance across all 1..n nodes, or -1 if unreachable.
 *
 * Time Complexity: O(E log V)
 * Space Complexity: O(V + E)
 */
public class LC0743_NetworkDelayTime {

    public int networkDelayTime(int[][] times, int n, int k) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i <= n; i++) adj.add(new ArrayList<>());
        for (int[] t : times) adj.get(t[0]).add(new int[]{t[1], t[2]});

        int[] dist = new int[n + 1];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[k] = 0;

        PriorityQueue<int[]> pq = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        pq.offer(new int[]{0, k});

        while (!pq.isEmpty()) {
            int[] cur = pq.poll();
            int d = cur[0], u = cur[1];
            if (d > dist[u]) continue;
            for (int[] edge : adj.get(u)) {
                int v = edge[0], w = edge[1];
                if (d + w < dist[v]) {
                    dist[v] = d + w;
                    pq.offer(new int[]{dist[v], v});
                }
            }
        }

        int max = 0;
        for (int i = 1; i <= n; i++) {
            if (dist[i] == Integer.MAX_VALUE) return -1;
            max = Math.max(max, dist[i]);
        }
        return max;
    }

    public static void main(String[] args) {
        LC0743_NetworkDelayTime sol = new LC0743_NetworkDelayTime();
        System.out.println(sol.networkDelayTime(new int[][]{{2,1,1},{2,3,1},{3,4,1}}, 4, 2)); // 2
    }
}
"""),
        ("LC0787_CheapestFlightsWithinKStops.java", "LC0787 Cheapest Flights Within K Stops", """import java.util.*;

/**
 * Problem: 787. Cheapest Flights Within K Stops
 * Difficulty: Medium
 * Category: Dynamic Programming, Depth-First Search, Breadth-First Search, Graph, Shortest Path
 *
 * Algorithm:
 * Bellman-Ford relaxed for k + 1 edges using previous-round copy of distances.
 * Guarantees at most k intermediate stops.
 *
 * Time Complexity: O(K * E)
 * Space Complexity: O(V)
 */
public class LC0787_CheapestFlightsWithinKStops {

    public int findCheapestPrice(int n, int[][] flights, int src, int dst, int k) {
        int[] dist = new int[n];
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[src] = 0;

        for (int i = 0; i <= k; i++) {
            int[] next = dist.clone();
            for (int[] f : flights) {
                if (dist[f[0]] != Integer.MAX_VALUE) {
                    next[f[1]] = Math.min(next[f[1]], dist[f[0]] + f[2]);
                }
            }
            dist = next;
        }
        return dist[dst] == Integer.MAX_VALUE ? -1 : dist[dst];
    }

    public static void main(String[] args) {
        LC0787_CheapestFlightsWithinKStops sol = new LC0787_CheapestFlightsWithinKStops();
        int[][] flights = {{0,1,100},{1,2,100},{2,0,100},{1,3,600},{2,3,200}};
        System.out.println(sol.findCheapestPrice(4, flights, 0, 3, 1)); // 700
    }
}
"""),
        ("LC0994_RottingOranges.java", "LC0994 Rotting Oranges", """import java.util.*;

/**
 * Problem: 994. Rotting Oranges
 * Difficulty: Medium
 * Category: Array, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Multi-source BFS seeding all initially rotten oranges into the queue at t = 0.
 * Expand level by level rotting adjacent fresh oranges until queue empties.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0994_RottingOranges {

    public int orangesRotting(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        Queue<int[]> q = new LinkedList<>();
        int fresh = 0;

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == 2) q.offer(new int[]{i, j});
                else if (grid[i][j] == 1) fresh++;
            }
        }
        if (fresh == 0) return 0;

        int minutes = 0;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty() && fresh > 0) {
            minutes++;
            int size = q.size();
            for (int i = 0; i < size; i++) {
                int[] cell = q.poll();
                for (int[] d : dirs) {
                    int nr = cell[0] + d[0], nc = cell[1] + d[1];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == 1) {
                        grid[nr][nc] = 2;
                        fresh--;
                        q.offer(new int[]{nr, nc});
                    }
                }
            }
        }
        return fresh == 0 ? minutes : -1;
    }

    public static void main(String[] args) {
        LC0994_RottingOranges sol = new LC0994_RottingOranges();
        System.out.println(sol.orangesRotting(new int[][]{{2,1,1},{1,1,0},{0,1,1}})); // 4
    }
}
"""),
        ("LC1091_ShortestPathBinaryMatrix.java", "LC1091 Shortest Path in Binary Matrix", """import java.util.*;

/**
 * Problem: 1091. Shortest Path in Binary Matrix
 * Difficulty: Medium
 * Category: Array, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Standard unweighted 8-directional BFS from (0, 0) to (n-1, n-1) marking visited cells in-place.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC1091_ShortestPathBinaryMatrix {

    public int shortestPathBinaryMatrix(int[][] grid) {
        int n = grid.length;
        if (grid[0][0] == 1 || grid[n - 1][n - 1] == 1) return -1;
        if (n == 1) return 1;

        Queue<int[]> q = new LinkedList<>();
        q.offer(new int[]{0, 0});
        grid[0][0] = 1;
        int steps = 1;
        int[][] dirs = {{-1,-1},{-1,0},{-1,1},{0,-1},{0,1},{1,-1},{1,0},{1,1}};

        while (!q.isEmpty()) {
            int size = q.size();
            for (int i = 0; i < size; i++) {
                int[] cur = q.poll();
                if (cur[0] == n - 1 && cur[1] == n - 1) return steps;
                for (int[] d : dirs) {
                    int nr = cur[0] + d[0], nc = cur[1] + d[1];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0) {
                        grid[nr][nc] = 1;
                        q.offer(new int[]{nr, nc});
                    }
                }
            }
            steps++;
        }
        return -1;
    }

    public static void main(String[] args) {
        LC1091_ShortestPathBinaryMatrix sol = new LC1091_ShortestPathBinaryMatrix();
        System.out.println(sol.shortestPathBinaryMatrix(new int[][]{{0,0,0},{1,1,0},{1,1,0}})); // 4
    }
}
"""),
        ("LC1584_MinCostConnectAllPoints.java", "LC1584 Min Cost to Connect All Points", """import java.util.*;

/**
 * Problem: 1584. Min Cost to Connect All Points
 * Difficulty: Medium
 * Category: Array, Union Find, Graph, Minimum Spanning Tree
 *
 * Algorithm:
 * Prim's dense-graph MST algorithm updating best distance to the growing tree without heap overhead.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1584_MinCostConnectAllPoints {

    public int minCostConnectPoints(int[][] points) {
        int n = points.length;
        boolean[] inMST = new boolean[n];
        int[] minDist = new int[n];
        Arrays.fill(minDist, Integer.MAX_VALUE);
        minDist[0] = 0;
        int cost = 0;

        for (int step = 0; step < n; step++) {
            int u = -1;
            for (int i = 0; i < n; i++) {
                if (!inMST[i] && (u == -1 || minDist[i] < minDist[u])) u = i;
            }
            inMST[u] = true;
            cost += minDist[u];

            for (int v = 0; v < n; v++) {
                if (!inMST[v]) {
                    int dist = Math.abs(points[u][0] - points[v][0]) + Math.abs(points[u][1] - points[v][1]);
                    if (dist < minDist[v]) minDist[v] = dist;
                }
            }
        }
        return cost;
    }

    public static void main(String[] args) {
        LC1584_MinCostConnectAllPoints sol = new LC1584_MinCostConnectAllPoints();
        System.out.println(sol.minCostConnectPoints(new int[][]{{0,0},{2,2},{3,10},{5,2},{7,0}})); // 20
    }
}
""")
    ],

    # -------------------------------------------------------------
    # Day 5: Heaps, Priority Queues & Design
    # -------------------------------------------------------------
    5: [
        ("LC0264_UglyNumberII.java", "LC0264 Ugly Number II", """/**
 * Problem: 264. Ugly Number II
 * Difficulty: Medium
 * Category: Hash Table, Math, Dynamic Programming, Heap
 *
 * Algorithm:
 * Three-pointer DP generating sorted ugly numbers cleanly via multiples of 2, 3, and 5.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0264_UglyNumberII {

    public int nthUglyNumber(int n) {
        int[] dp = new int[n];
        dp[0] = 1;
        int p2 = 0, p3 = 0, p5 = 0;

        for (int i = 1; i < n; i++) {
            int next2 = dp[p2] * 2, next3 = dp[p3] * 3, next5 = dp[p5] * 5;
            int min = Math.min(next2, Math.min(next3, next5));
            dp[i] = min;
            if (min == next2) p2++;
            if (min == next3) p3++;
            if (min == next5) p5++;
        }
        return dp[n - 1];
    }

    public static void main(String[] args) {
        LC0264_UglyNumberII sol = new LC0264_UglyNumberII();
        System.out.println(sol.nthUglyNumber(10)); // 12
    }
}
"""),
        ("LC0355_DesignTwitter.java", "LC0355 Design Twitter", """import java.util.*;

/**
 * Problem: 355. Design Twitter
 * Difficulty: Medium
 * Category: Hash Table, Linked List, Design, Heap
 *
 * Algorithm:
 * Store per-user tweet linked nodes stamped with global time counter.
 * K-way merge top 10 tweets from self + followees using a max-heap.
 *
 * Time Complexity: O(K log F)
 * Space Complexity: O(U + T)
 */
public class LC0355_DesignTwitter {

    private int timestamp = 0;
    private Map<Integer, Tweet> tweets = new HashMap<>();
    private Map<Integer, Set<Integer>> following = new HashMap<>();

    private static class Tweet {
        int id, time;
        Tweet next;
        Tweet(int id, int time, Tweet next) {
            this.id = id;
            this.time = time;
            this.next = next;
        }
    }

    public void postTweet(int userId, int tweetId) {
        tweets.put(userId, new Tweet(tweetId, ++timestamp, tweets.get(userId)));
    }

    public List<Integer> getNewsFeed(int userId) {
        PriorityQueue<Tweet> pq = new PriorityQueue<>((a, b) -> b.time - a.time);
        Set<Integer> users = new HashSet<>(following.getOrDefault(userId, Collections.emptySet()));
        users.add(userId);
        for (int uid : users) {
            if (tweets.get(uid) != null) pq.offer(tweets.get(uid));
        }
        List<Integer> feed = new ArrayList<>();
        while (!pq.isEmpty() && feed.size() < 10) {
            Tweet top = pq.poll();
            feed.add(top.id);
            if (top.next != null) pq.offer(top.next);
        }
        return feed;
    }

    public void follow(int followerId, int followeeId) {
        following.computeIfAbsent(followerId, k -> new HashSet<>()).add(followeeId);
    }

    public void unfollow(int followerId, int followeeId) {
        Set<Integer> set = following.get(followerId);
        if (set != null) set.remove(followeeId);
    }

    public static void main(String[] args) {
        LC0355_DesignTwitter twitter = new LC0355_DesignTwitter();
        twitter.postTweet(1, 5);
        System.out.println(twitter.getNewsFeed(1)); // [5]
        twitter.follow(1, 2);
        twitter.postTweet(2, 6);
        System.out.println(twitter.getNewsFeed(1)); // [6, 5]
    }
}
"""),
        ("LC0502_IPO.java", "LC0502 IPO", """import java.util.*;

/**
 * Problem: 502. IPO
 * Difficulty: Hard
 * Category: Array, Greedy, Sorting, Heap
 *
 * Algorithm:
 * Sort projects ascending by required capital.
 * Push all projects affordable under current capital w into a max-heap of profits; greedily pick top profit k times.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0502_IPO {

    public int findMaximizedCapital(int k, int w, int[] profits, int[] capital) {
        int n = profits.length;
        int[][] projects = new int[n][2];
        for (int i = 0; i < n; i++) projects[i] = new int[]{capital[i], profits[i]};
        Arrays.sort(projects, Comparator.comparingInt(a -> a[0]));

        PriorityQueue<Integer> maxProfit = new PriorityQueue<>(Collections.reverseOrder());
        int idx = 0;
        for (int i = 0; i < k; i++) {
            while (idx < n && projects[idx][0] <= w) {
                maxProfit.offer(projects[idx++][1]);
            }
            if (maxProfit.isEmpty()) break;
            w += maxProfit.poll();
        }
        return w;
    }

    public static void main(String[] args) {
        LC0502_IPO sol = new LC0502_IPO();
        System.out.println(sol.findMaximizedCapital(2, 0, new int[]{1,2,3}, new int[]{0,1,1})); // 4
    }
}
"""),
        ("LC0692_TopKFrequentWords.java", "LC0692 Top K Frequent Words", """import java.util.*;

/**
 * Problem: 692. Top K Frequent Words
 * Difficulty: Medium
 * Category: Hash Table, String, Sorting, Heap, Trie
 *
 * Algorithm:
 * Count frequencies with HashMap, maintain size-k min-heap keeping highest frequency and earliest lexicographical order.
 *
 * Time Complexity: O(N log K)
 * Space Complexity: O(N)
 */
public class LC0692_TopKFrequentWords {

    public List<String> topKFrequent(String[] words, int k) {
        Map<String, Integer> freq = new HashMap<>();
        for (String w : words) freq.merge(w, 1, Integer::sum);

        PriorityQueue<String> pq = new PriorityQueue<>((a, b) -> {
            int cmp = freq.get(a) - freq.get(b);
            return cmp != 0 ? cmp : b.compareTo(a);
        });

        for (String w : freq.keySet()) {
            pq.offer(w);
            if (pq.size() > k) pq.poll();
        }

        LinkedList<String> res = new LinkedList<>();
        while (!pq.isEmpty()) res.addFirst(pq.poll());
        return res;
    }

    public static void main(String[] args) {
        LC0692_TopKFrequentWords sol = new LC0692_TopKFrequentWords();
        System.out.println(sol.topKFrequent(new String[]{"i","love","leetcode","i","love","coding"}, 2));
    }
}
"""),
        ("LC0703_KthLargestElementInStream.java", "LC0703 Kth Largest Element in a Stream", """import java.util.*;

/**
 * Problem: 703. Kth Largest Element in a Stream
 * Difficulty: Easy
 * Category: Tree, Design, Binary Search Tree, Heap, Data Stream
 *
 * Algorithm:
 * Maintain a min-heap bounded to size k; the root always equals the kth largest stream element.
 *
 * Time Complexity: O(log K)
 * Space Complexity: O(K)
 */
public class LC0703_KthLargestElementInStream {

    private final int k;
    private final PriorityQueue<Integer> pq = new PriorityQueue<>();

    public LC0703_KthLargestElementInStream(int k, int[] nums) {
        this.k = k;
        for (int n : nums) add(n);
    }

    public int add(int val) {
        pq.offer(val);
        if (pq.size() > k) pq.poll();
        return pq.peek();
    }

    public static void main(String[] args) {
        LC0703_KthLargestElementInStream kth = new LC0703_KthLargestElementInStream(3, new int[]{4, 5, 8, 2});
        System.out.println(kth.add(3)); // 4
        System.out.println(kth.add(5)); // 5
    }
}
"""),
        ("LC0973_KClosestPointsToOrigin.java", "LC0973 K Closest Points to Origin", """import java.util.*;

/**
 * Problem: 973. K Closest Points to Origin
 * Difficulty: Medium
 * Category: Array, Math, Divide and Conquer, Geometry, Sorting, Heap
 *
 * Algorithm:
 * Maintain a max-heap of size k ordered by squared Euclidean distance x^2 + y^2.
 *
 * Time Complexity: O(N log K)
 * Space Complexity: O(K)
 */
public class LC0973_KClosestPointsToOrigin {

    public int[][] kClosest(int[][] points, int k) {
        PriorityQueue<int[]> maxHeap = new PriorityQueue<>(
            (a, b) -> (b[0] * b[0] + b[1] * b[1]) - (a[0] * a[0] + a[1] * a[1])
        );
        for (int[] p : points) {
            maxHeap.offer(p);
            if (maxHeap.size() > k) maxHeap.poll();
        }
        return maxHeap.toArray(new int[k][]);
    }

    public static void main(String[] args) {
        LC0973_KClosestPointsToOrigin sol = new LC0973_KClosestPointsToOrigin();
        System.out.println(Arrays.deepToString(sol.kClosest(new int[][]{{1,3},{-2,2}}, 1))); // [[-2, 2]]
    }
}
""")
    ],

    # -------------------------------------------------------------
    # Day 6: Binary Search, Math & Prefix Sums
    # -------------------------------------------------------------
    6: [
        ("LC0007_ReverseInteger.java", "LC0007 Reverse Integer", """/**
 * Problem: 7. Reverse Integer
 * Difficulty: Medium
 * Category: Math
 *
 * Algorithm:
 * Pop digits via modulo 10 and push onto reversed accumulator while checking 32-bit signed overflow bounds before multiplication.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0007_ReverseInteger {

    public int reverse(int x) {
        int rev = 0;
        while (x != 0) {
            int digit = x % 10;
            x /= 10;
            if (rev > Integer.MAX_VALUE / 10 || (rev == Integer.MAX_VALUE / 10 && digit > 7)) return 0;
            if (rev < Integer.MIN_VALUE / 10 || (rev == Integer.MIN_VALUE / 10 && digit < -8)) return 0;
            rev = rev * 10 + digit;
        }
        return rev;
    }

    public static void main(String[] args) {
        LC0007_ReverseInteger sol = new LC0007_ReverseInteger();
        System.out.println(sol.reverse(123));   // 321
        System.out.println(sol.reverse(-123));  // -321
    }
}
"""),
        ("LC0009_PalindromeNumber.java", "LC0009 Palindrome Number", """/**
 * Problem: 9. Palindrome Number
 * Difficulty: Easy
 * Category: Math
 *
 * Algorithm:
 * Reverse only the second half of digits and compare with the remaining first half without extra string allocation.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0009_PalindromeNumber {

    public boolean isPalindrome(int x) {
        if (x < 0 || (x % 10 == 0 && x != 0)) return false;
        int half = 0;
        while (x > half) {
            half = half * 10 + x % 10;
            x /= 10;
        }
        return x == half || x == half / 10;
    }

    public static void main(String[] args) {
        LC0009_PalindromeNumber sol = new LC0009_PalindromeNumber();
        System.out.println(sol.isPalindrome(121));  // true
        System.out.println(sol.isPalindrome(-121)); // false
    }
}
"""),
        ("LC0050_PowXN.java", "LC0050 Pow(x, n)", """/**
 * Problem: 50. Pow(x, n)
 * Difficulty: Medium
 * Category: Math, Recursion
 *
 * Algorithm:
 * Iterative binary exponentiation using long exponent to handle Integer.MIN_VALUE safely.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0050_PowXN {

    public double myPow(double x, int n) {
        long exp = n;
        if (exp < 0) {
            x = 1.0 / x;
            exp = -exp;
        }
        double res = 1.0;
        while (exp > 0) {
            if ((exp & 1L) == 1L) res *= x;
            x *= x;
            exp >>= 1;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0050_PowXN sol = new LC0050_PowXN();
        System.out.println(sol.myPow(2.0, 10)); // 1024.0
        System.out.println(sol.myPow(2.0, -2)); // 0.25
    }
}
"""),
        ("LC0204_CountPrimes.java", "LC0204 Count Primes", """import java.util.*;

/**
 * Problem: 204. Count Primes
 * Difficulty: Medium
 * Category: Array, Math, Enumeration, Number Theory
 *
 * Algorithm:
 * Sieve of Eratosthenes marking composite multiples starting at i * i for each prime i < sqrt(n).
 *
 * Time Complexity: O(N log log N)
 * Space Complexity: O(N)
 */
public class LC0204_CountPrimes {

    public int countPrimes(int n) {
        if (n <= 2) return 0;
        boolean[] isComposite = new boolean[n];
        for (int i = 2; i * i < n; i++) {
            if (!isComposite[i]) {
                for (int j = i * i; j < n; j += i) isComposite[j] = true;
            }
        }
        int count = 0;
        for (int i = 2; i < n; i++) {
            if (!isComposite[i]) count++;
        }
        return count;
    }

    public static void main(String[] args) {
        LC0204_CountPrimes sol = new LC0204_CountPrimes();
        System.out.println(sol.countPrimes(10)); // 4
    }
}
"""),
        ("LC0525_ContiguousArray.java", "LC0525 Contiguous Array", """import java.util.*;

/**
 * Problem: 525. Contiguous Array
 * Difficulty: Medium
 * Category: Array, Hash Table, Prefix Sum
 *
 * Algorithm:
 * Map 0 -> -1 and 1 -> +1; track earliest index seen for each running prefix sum in a HashMap.
 * Matching prefix sums span equal counts of 0s and 1s.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0525_ContiguousArray {

    public int findMaxLength(int[] nums) {
        Map<Integer, Integer> firstSeen = new HashMap<>();
        firstSeen.put(0, -1);
        int sum = 0, maxLen = 0;

        for (int i = 0; i < nums.length; i++) {
            sum += (nums[i] == 1 ? 1 : -1);
            if (firstSeen.containsKey(sum)) {
                maxLen = Math.max(maxLen, i - firstSeen.get(sum));
            } else {
                firstSeen.put(sum, i);
            }
        }
        return maxLen;
    }

    public static void main(String[] args) {
        LC0525_ContiguousArray sol = new LC0525_ContiguousArray();
        System.out.println(sol.findMaxLength(new int[]{0, 1, 0})); // 2
    }
}
"""),
        ("LC0560_SubarraySumEqualsK.java", "LC0560 Subarray Sum Equals K", """import java.util.*;

/**
 * Problem: 560. Subarray Sum Equals K
 * Difficulty: Medium
 * Category: Array, Hash Table, Prefix Sum
 *
 * Algorithm:
 * Maintain HashMap from prefix sum -> frequency.
 * At each step, add counts of (prefixSum - k) already observed.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0560_SubarraySumEqualsK {

    public int subarraySum(int[] nums, int k) {
        Map<Integer, Integer> counts = new HashMap<>();
        counts.put(0, 1);
        int sum = 0, res = 0;

        for (int n : nums) {
            sum += n;
            res += counts.getOrDefault(sum - k, 0);
            counts.merge(sum, 1, Integer::sum);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0560_SubarraySumEqualsK sol = new LC0560_SubarraySumEqualsK();
        System.out.println(sol.subarraySum(new int[]{1, 1, 1}, 2)); // 2
    }
}
""")
    ],

    # -------------------------------------------------------------
    # Day 7: Trees, BST & Traversals
    # -------------------------------------------------------------
    7: [
        ("LC0114_FlattenBinaryTreeToLinkedList.java", "LC0114 Flatten Binary Tree to Linked List", """/**
 * Problem: 114. Flatten Binary Tree to Linked List
 * Difficulty: Medium
 * Category: Linked List, Stack, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Morris-style O(1) space rewiring: connect rightmost node of left subtree to current right child, move left to right.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0114_FlattenBinaryTreeToLinkedList {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public void flatten(TreeNode root) {
        TreeNode cur = root;
        while (cur != null) {
            if (cur.left != null) {
                TreeNode prev = cur.left;
                while (prev.right != null) prev = prev.right;
                prev.right = cur.right;
                cur.right = cur.left;
                cur.left = null;
            }
            cur = cur.right;
        }
    }

    public static void main(String[] args) {
        LC0114_FlattenBinaryTreeToLinkedList sol = new LC0114_FlattenBinaryTreeToLinkedList();
        TreeNode root = new TreeNode(1);
        root.left = new TreeNode(2);
        root.right = new TreeNode(5);
        sol.flatten(root);
        System.out.println(root.val + " -> " + root.right.val + " -> " + root.right.right.val); // 1 -> 2 -> 5
    }
}
"""),
        ("LC0116_PopulatingNextRightPointers.java", "LC0116 Populating Next Right Pointers in Each Node", """/**
 * Problem: 116. Populating Next Right Pointers in Each Node
 * Difficulty: Medium
 * Category: Linked List, Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * Level-by-level traversal using previously established next pointers in O(1) space.
 * Wire cur.left.next = cur.right and cur.right.next = cur.next.left.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0116_PopulatingNextRightPointers {

    public static class Node {
        int val;
        Node left, right, next;
        Node(int v) { val = v; }
    }

    public Node connect(Node root) {
        Node leftmost = root;
        while (leftmost != null && leftmost.left != null) {
            Node cur = leftmost;
            while (cur != null) {
                cur.left.next = cur.right;
                if (cur.next != null) cur.right.next = cur.next.left;
                cur = cur.next;
            }
            leftmost = leftmost.left;
        }
        return root;
    }

    public static void main(String[] args) {
        LC0116_PopulatingNextRightPointers sol = new LC0116_PopulatingNextRightPointers();
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);
        sol.connect(root);
        System.out.println("2.next = " + root.left.next.val); // 3
    }
}
"""),
        ("LC0144_BinaryTreePreorderTraversal.java", "LC0144 Binary Tree Preorder Traversal", """import java.util.*;

/**
 * Problem: 144. Binary Tree Preorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Iterative explicit stack pushing right child before left child so left processes first.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0144_BinaryTreePreorderTraversal {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public List<Integer> preorderTraversal(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        if (root == null) return res;
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);

        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            res.add(node.val);
            if (node.right != null) stack.push(node.right);
            if (node.left != null) stack.push(node.left);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0144_BinaryTreePreorderTraversal sol = new LC0144_BinaryTreePreorderTraversal();
        TreeNode root = new TreeNode(1);
        root.right = new TreeNode(2);
        root.right.left = new TreeNode(3);
        System.out.println(sol.preorderTraversal(root)); // [1, 2, 3]
    }
}
"""),
        ("LC0145_BinaryTreePostorderTraversal.java", "LC0145 Binary Tree Postorder Traversal", """import java.util.*;

/**
 * Problem: 145. Binary Tree Postorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Reverse modified preorder (Root -> Right -> Left) using LinkedList.addFirst.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0145_BinaryTreePostorderTraversal {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public List<Integer> postorderTraversal(TreeNode root) {
        LinkedList<Integer> res = new LinkedList<>();
        if (root == null) return res;
        Deque<TreeNode> stack = new ArrayDeque<>();
        stack.push(root);

        while (!stack.isEmpty()) {
            TreeNode node = stack.pop();
            res.addFirst(node.val);
            if (node.left != null) stack.push(node.left);
            if (node.right != null) stack.push(node.right);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0145_BinaryTreePostorderTraversal sol = new LC0145_BinaryTreePostorderTraversal();
        TreeNode root = new TreeNode(1);
        root.right = new TreeNode(2);
        root.right.left = new TreeNode(3);
        System.out.println(sol.postorderTraversal(root)); // [3, 2, 1]
    }
}
"""),
        ("LC0235_LowestCommonAncestorBST.java", "LC0235 Lowest Common Ancestor of a Binary Search Tree", """/**
 * Problem: 235. Lowest Common Ancestor of a Binary Search Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Search Tree, Binary Tree
 *
 * Algorithm:
 * Exploit BST ordering iteratively: descend left if both < root, right if both > root, else root is the split point.
 *
 * Time Complexity: O(H)
 * Space Complexity: O(1)
 */
public class LC0235_LowestCommonAncestorBST {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public TreeNode lowestCommonAncestor(TreeNode root, TreeNode p, TreeNode q) {
        TreeNode cur = root;
        while (cur != null) {
            if (p.val < cur.val && q.val < cur.val) cur = cur.left;
            else if (p.val > cur.val && q.val > cur.val) cur = cur.right;
            else return cur;
        }
        return null;
    }

    public static void main(String[] args) {
        LC0235_LowestCommonAncestorBST sol = new LC0235_LowestCommonAncestorBST();
        TreeNode root = new TreeNode(6);
        root.left = new TreeNode(2);
        root.right = new TreeNode(8);
        System.out.println("LCA: " + sol.lowestCommonAncestor(root, root.left, root.right).val); // 6
    }
}
"""),
        ("LC0617_MergeTwoBinaryTrees.java", "LC0617 Merge Two Binary Trees", """/**
 * Problem: 617. Merge Two Binary Trees
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * Simultaneous recursive DFS returning non-null branch when one tree terminates early, summing values when both overlap.
 *
 * Time Complexity: O(minM_N)
 * Space Complexity: O(minH1_H2)
 */
public class LC0617_MergeTwoBinaryTrees {

    public static class TreeNode {
        int val;
        TreeNode left, right;
        TreeNode(int v) { val = v; }
    }

    public TreeNode mergeTrees(TreeNode root1, TreeNode root2) {
        if (root1 == null) return root2;
        if (root2 == null) return root1;
        TreeNode merged = new TreeNode(root1.val + root2.val);
        merged.left = mergeTrees(root1.left, root2.left);
        merged.right = mergeTrees(root1.right, root2.right);
        return merged;
    }

    public static void main(String[] args) {
        LC0617_MergeTwoBinaryTrees sol = new LC0617_MergeTwoBinaryTrees();
        TreeNode t1 = new TreeNode(1); t1.left = new TreeNode(3);
        TreeNode t2 = new TreeNode(2); t2.right = new TreeNode(3);
        TreeNode res = sol.mergeTrees(t1, t2);
        System.out.println("Merged root: " + res.val); // 3
    }
}
""")
    ]
}


def verify_no_duplicates():
    existing_ids = set()
    for f in os.listdir(ROOT):
        m = re.match(r"LC(\d+)_.*\.java$", f)
        if m:
            existing_ids.add(int(m.group(1)))

    seen_new = set()
    for day, probrecs in PROBLEMS.items():
        assert len(probrecs) == 6, f"Day {day} does not have 6 problems"
        for filename, _, _ in probrecs:
            m = re.match(r"LC(\d+)_.*\.java$", filename)
            assert m, f"Bad filename format: {filename}"
            pid = int(m.group(1))
            assert pid not in existing_ids, f"Duplicate ID {pid} ({filename}) already in repository root!"
            assert pid not in seen_new, f"Duplicate ID {pid} ({filename}) within Week 4!"
            seen_new.add(pid)
    print(f"[✓] Verified {len(seen_new)} brand-new problem IDs with 0 duplicates against {len(existing_ids)} existing root files.")


def generate_all_solutions():
    print("[*] Generating 42 Java solutions into staging/day1 through staging/day7...")
    for day, probrecs in PROBLEMS.items():
        day_dir = os.path.join(ROOT, "staging", f"day{day}")
        if os.path.isdir(day_dir):
            shutil.rmtree(day_dir)
        os.makedirs(day_dir, exist_ok=True)
        for filename, _, code in probrecs:
            filepath = os.path.join(day_dir, filename)
            with open(filepath, "w", encoding="utf-8", newline="\n") as f:
                f.write(code.strip() + "\n")
            print(f"  -> Generated {os.path.relpath(filepath, ROOT)}")
    print("[+] All 42 solutions generated successfully.")


def generate_day_scripts():
    print("[*] Generating daily shell scripts day1.sh through day7.sh...")
    for day, probrecs in PROBLEMS.items():
        sh_path = os.path.join(ROOT, f"day{day}.sh")
        lines = [
            "#!/bin/bash",
            "# =================================================================",
            f"# Day {day} LeetCode Submissions (6 Sequential Java Contributions)",
            "# Compatible with Termux (Android) and standard Linux/macOS bash",
            "# =================================================================",
            "set -e",
            "",
            'SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"',
            'cd "$SCRIPT_DIR"',
            "",
            'echo "================================================================"',
            f'echo "🚀 Executing Day {day} Submissions (6 Problems in Java)"',
            'echo "================================================================"',
            "",
            "if ! command -v git &> /dev/null; then",
            '    echo "[-] Git is not installed. In Termux, run: pkg install git"',
            "    exit 1",
            "fi",
            "",
            'echo "[*] Syncing with remote repository..."',
            "git pull --rebase origin main || true",
            ""
        ]

        for i, (filename, title, _) in enumerate(probrecs, 1):
            lines.extend([
                f"# [{i}/6] {filename}",
                f'echo "[*] Processing [{i}/6]: {title}..."',
                f'if [ -f "./{filename}" ] && git ls-files --error-unmatch "./{filename}" >/dev/null 2>&1 && git diff --quiet HEAD -- "./{filename}"; then',
                f'    echo "    [✓] {filename} is already committed in git repository."',
                'else',
                f'    cp "staging/day{day}/{filename}" "./{filename}"',
                f'    git add "{filename}"',
                f'    git commit -m "feat(leetcode): solve {title} in Java"',
                f'    echo "    [+] Committed [{i}/6]: {title}"',
                '    command -v sleep >/dev/null 2>&1 && sleep 2 || true',
                'fi',
                ""
            ])

        lines.extend([
            'echo "================================================================"',
            f'echo "[*] Day {day} commits recorded! Pushing to GitHub..."',
            'echo "================================================================"',
            "git push origin main || git push",
            "",
            'echo ""',
            f'echo "🎉 [SUCCESS] Day {day} complete! 6 contributions pushed to GitHub."',
            'echo "================================================================"',
            ""
        ])

        with open(sh_path, "wb") as f:
            f.write("\n".join(lines).encode("utf-8"))
        print(f"  -> Generated {os.path.basename(sh_path)}")


def generate_auto_detector_scripts():
    print("[*] Generating auto-detector and smart master runner scripts...")

    auto_sh_path = os.path.join(ROOT, "auto_submit.sh")
    auto_sh_content = """#!/bin/bash
# =================================================================
# 🧠 Intelligent Auto-Detector & Daily Submissions Runner
# Automatically detects what has already been solved/pushed to GitHub
# and seamlessly runs the next pending batch without manual checking.
# Compatible with Termux (Android) and standard Linux/macOS bash.
# =================================================================
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "================================================================"
echo "⚡ LeetCode Auto-Detector & Submission Engine"
echo "================================================================"

if ! command -v git &> /dev/null; then
    echo "[-] Git is not installed. In Termux, run: pkg install git"
    exit 1
fi

echo "[*] Fetching latest status from GitHub..."
git pull --rebase origin main 2>/dev/null || true

TOTAL_ROOT=$(find . -maxdepth 1 -name "LC*.java" | wc -l | tr -d ' ')
echo "[*] Total Java solutions currently active in root: $TOTAL_ROOT"
echo "----------------------------------------------------------------"

NEXT_DAY=""
ALL_DONE=true

for day in 1 2 3 4 5 6 7; do
    DAY_DIR="staging/day$day"
    if [ ! -d "$DAY_DIR" ]; then
        continue
    fi

    TOTAL_DAY=0
    DONE_DAY=0

    for f in "$DAY_DIR"/LC*.java; do
        [ -e "$f" ] || continue
        TOTAL_DAY=$((TOTAL_DAY + 1))
        BNAME=$(basename "$f")
        if [ -f "./$BNAME" ]; then
            DONE_DAY=$((DONE_DAY + 1))
        fi
    done

    if [ "$DONE_DAY" -eq "$TOTAL_DAY" ] && [ "$TOTAL_DAY" -gt 0 ]; then
        echo "  [✓] Day $day: Completed ($DONE_DAY/$TOTAL_DAY uploaded)"
    elif [ "$DONE_DAY" -gt 0 ] && [ "$DONE_DAY" -lt "$TOTAL_DAY" ]; then
        echo "  [⚡] Day $day: Partially complete ($DONE_DAY/$TOTAL_DAY uploaded, $((TOTAL_DAY - DONE_DAY)) pending)"
        if [ -z "$NEXT_DAY" ]; then
            NEXT_DAY="$day"
            ALL_DONE=false
        fi
    else
        echo "  [ ] Day $day: Queued (0/$TOTAL_DAY uploaded)"
        if [ -z "$NEXT_DAY" ]; then
            NEXT_DAY="$day"
            ALL_DONE=false
        fi
    fi
done

echo "----------------------------------------------------------------"

if [ "$1" == "status" ] || [ "$1" == "--status" ] || [ "$1" == "-s" ]; then
    echo "[*] Status check complete."
    if [ "$ALL_DONE" = true ]; then
        echo "🎉 All 42 problems across Days 1-7 are fully submitted!"
    else
        echo "⚡ Next batch queued: DAY $NEXT_DAY. Run './auto_submit.sh' to execute."
    fi
    exit 0
fi

if [ -n "$1" ] && [ "$1" != "auto" ] && [ "$1" != "--auto" ]; then
    TARGET_DAY="$1"
    echo "[!] User requested override: Day $TARGET_DAY"
else
    if [ "$ALL_DONE" = true ]; then
        echo "🎉 All 42 problems across Days 1-7 have already been submitted!"
        echo "[*] Nothing pending to upload. You're fully up-to-date!"
        exit 0
    fi
    TARGET_DAY="$NEXT_DAY"
    echo "⚡ Auto-detected next pending batch: DAY $TARGET_DAY"
fi

if [ ! -f "day${TARGET_DAY}.sh" ]; then
    echo "[-] Error: day${TARGET_DAY}.sh not found!"
    exit 1
fi

echo "[*] Launching execution for Day $TARGET_DAY..."
if command -v chmod &> /dev/null; then
    chmod +x "day${TARGET_DAY}.sh" || true
fi

sh "day${TARGET_DAY}.sh"
"""
    with open(auto_sh_path, "wb") as f:
        f.write(auto_sh_content.encode("utf-8"))
    print(f"  -> Generated {os.path.basename(auto_sh_path)}")

    run_sh_path = os.path.join(ROOT, "run_day.sh")
    run_sh_content = """#!/bin/bash
# Master Daily Runner with Auto-Detector for Termux (Android) / Linux
set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if command -v chmod &> /dev/null; then
    chmod +x auto_submit.sh || true
fi

if [ "$1" == "status" ] || [ "$1" == "--status" ]; then
    sh auto_submit.sh --status
elif [ -n "$1" ]; then
    sh auto_submit.sh "$1"
else
    sh auto_submit.sh auto
fi
"""
    with open(run_sh_path, "wb") as f:
        f.write(run_sh_content.encode("utf-8"))
    print(f"  -> Updated {os.path.basename(run_sh_path)}")


if __name__ == "__main__":
    verify_no_duplicates()
    generate_all_solutions()
    generate_day_scripts()
    generate_auto_detector_scripts()
    print("\n[+] Week 4 build suite completed successfully.")

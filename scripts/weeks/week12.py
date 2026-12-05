WEEK_NUM = 12
WEEK_THEME = "Dynamic Programming II (Grid, Game & Intervals)"

DAYS = {
    1: [
        ("LC0087_ScrambleString.java", "LC0087 Scramble String", """import java.util.*;

/**
 * Problem: 87. Scramble String
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Memoized recursion with character frequency pruning testing unswapped and swapped splits at length k.
 *
 * Time Complexity: O(N^4)
 * Space Complexity: O(N^3)
 */
public class LC0087_ScrambleString {
    private final Map<String, Boolean> memo = new HashMap<>();

    public boolean isScramble(String s1, String s2) {
        if (s1.equals(s2)) return true;
        String key = s1 + "|" + s2;
        if (memo.containsKey(key)) return memo.get(key);
        int n = s1.length();
        int[] cnt = new int[26];
        for (int i = 0; i < n; i++) { cnt[s1.charAt(i) - 'a']++; cnt[s2.charAt(i) - 'a']--; }
        for (int x : cnt) if (x != 0) { memo.put(key, false); return false; }

        for (int k = 1; k < n; k++) {
            boolean noSwap = isScramble(s1.substring(0, k), s2.substring(0, k)) && isScramble(s1.substring(k), s2.substring(k));
            boolean swap = isScramble(s1.substring(0, k), s2.substring(n - k)) && isScramble(s1.substring(k), s2.substring(0, n - k));
            if (noSwap || swap) { memo.put(key, true); return true; }
        }
        memo.put(key, false);
        return false;
    }

    public static void main(String[] args) {
        LC0087_ScrambleString sol = new LC0087_ScrambleString();
        System.out.println(sol.isScramble("great", "rgeat")); // true
    }
}
"""),
        ("LC0140_WordBreakII.java", "LC0140 Word Break II", """import java.util.*;

/**
 * Problem: 140. Word Break II
 * Difficulty: Hard
 * Category: Array, Hash Table, String, Dynamic Programming, Backtracking, Trie
 *
 * Algorithm:
 * Memoized top-down DFS constructing sentence suffixes from every matching dictionary prefix.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N * 2^N)
 */
public class LC0140_WordBreakII {
    public List<String> wordBreak(String s, List<String> wordDict) {
        return dfs(s, 0, new HashSet<>(wordDict), new HashMap<>());
    }

    private List<String> dfs(String s, int idx, Set<String> dict, Map<Integer, List<String>> memo) {
        if (memo.containsKey(idx)) return memo.get(idx);
        List<String> res = new ArrayList<>();
        if (idx == s.length()) { res.add(""); return res; }
        for (int end = idx + 1; end <= s.length(); end++) {
            String w = s.substring(idx, end);
            if (dict.contains(w)) {
                for (String sub : dfs(s, end, dict, memo)) {
                    res.add(sub.isEmpty() ? w : w + " " + sub);
                }
            }
        }
        memo.put(idx, res);
        return res;
    }

    public static void main(String[] args) {
        LC0140_WordBreakII sol = new LC0140_WordBreakII();
        System.out.println(sol.wordBreak("catsanddog", Arrays.asList("cat","cats","and","sand","dog")));
    }
}
"""),
        ("LC0174_DungeonGame.java", "LC0174 Dungeon Game", """import java.util.*;

/**
 * Problem: 174. Dungeon Game
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Bottom-right to top-left reverse grid DP computing minimum positive health required at each cell.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0174_DungeonGame {
    public int calculateMinimumHP(int[][] dungeon) {
        int m = dungeon.length, n = dungeon[0].length;
        int[][] dp = new int[m + 1][n + 1];
        for (int[] row : dp) Arrays.fill(row, Integer.MAX_VALUE);
        dp[m][n - 1] = dp[m - 1][n] = 1;
        for (int r = m - 1; r >= 0; r--) {
            for (int c = n - 1; c >= 0; c--) {
                int need = Math.min(dp[r + 1][c], dp[r][c + 1]) - dungeon[r][c];
                dp[r][c] = Math.max(1, need);
            }
        }
        return dp[0][0];
    }

    public static void main(String[] args) {
        LC0174_DungeonGame sol = new LC0174_DungeonGame();
        System.out.println(sol.calculateMinimumHP(new int[][]{{-2,-3,3},{-5,-10,1},{10,30,-5}})); // 7
    }
}
"""),
        ("LC0312_BurstBalloons.java", "LC0312 Burst Balloons", """/**
 * Problem: 312. Burst Balloons
 * Difficulty: Hard
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Interval DP choosing last balloon k to burst inside padded boundary (l, r) so subproblems stay independent.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC0312_BurstBalloons {
    public int maxCoins(int[] nums) {
        int n = nums.length;
        int[] a = new int[n + 2];
        a[0] = a[n + 1] = 1;
        System.arraycopy(nums, 0, a, 1, n);
        int[][] dp = new int[n + 2][n + 2];
        for (int len = 2; len < n + 2; len++) {
            for (int l = 0; l + len < n + 2; l++) {
                int r = l + len;
                for (int k = l + 1; k < r; k++) {
                    dp[l][r] = Math.max(dp[l][r], a[l] * a[k] * a[r] + dp[l][k] + dp[k][r]);
                }
            }
        }
        return dp[0][n + 1];
    }

    public static void main(String[] args) {
        LC0312_BurstBalloons sol = new LC0312_BurstBalloons();
        System.out.println(sol.maxCoins(new int[]{3, 1, 5, 8})); // 167
    }
}
"""),
        ("LC0329_LongestIncreasingPathMatrix.java", "LC0329 Longest Increasing Path in a Matrix", """/**
 * Problem: 329. Longest Increasing Path in a Matrix
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Depth-First Search, Matrix, Memoization
 *
 * Algorithm:
 * Memoized DFS exploring strictly increasing 4-directional steps avoiding visited set overhead.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0329_LongestIncreasingPathMatrix {
    private static final int[][] DIRS = {{1,0},{-1,0},{0,1},{0,-1}};

    public int longestIncreasingPath(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length, best = 0;
        int[][] memo = new int[m][n];
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) best = Math.max(best, dfs(matrix, r, c, memo));
        return best;
    }

    private int dfs(int[][] mat, int r, int c, int[][] memo) {
        if (memo[r][c] != 0) return memo[r][c];
        int max = 1;
        for (int[] d : DIRS) {
            int nr = r + d[0], nc = c + d[1];
            if (nr >= 0 && nr < mat.length && nc >= 0 && nc < mat[0].length && mat[nr][nc] > mat[r][c]) {
                max = Math.max(max, 1 + dfs(mat, nr, nc, memo));
            }
        }
        return memo[r][c] = max;
    }

    public static void main(String[] args) {
        LC0329_LongestIncreasingPathMatrix sol = new LC0329_LongestIncreasingPathMatrix();
        System.out.println(sol.longestIncreasingPath(new int[][]{{9,9,4},{6,6,8},{2,1,1}})); // 4
    }
}
"""),
        ("LC0354_RussianDollEnvelopes.java", "LC0354 Russian Doll Envelopes", """import java.util.*;

/**
 * Problem: 354. Russian Doll Envelopes
 * Difficulty: Hard
 * Category: Array, Binary Search, Dynamic Programming, Sorting
 *
 * Algorithm:
 * Sort width ascending and height descending on ties, then compute LIS over heights via binary search.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0354_RussianDollEnvelopes {
    public int maxEnvelopes(int[][] envelopes) {
        Arrays.sort(envelopes, (a, b) -> a[0] != b[0] ? a[0] - b[0] : b[1] - a[1]);
        int[] tails = new int[envelopes.length];
        int len = 0;
        for (int[] env : envelopes) {
            int idx = Arrays.binarySearch(tails, 0, len, env[1]);
            if (idx < 0) idx = -(idx + 1);
            tails[idx] = env[1];
            if (idx == len) len++;
        }
        return len;
    }

    public static void main(String[] args) {
        LC0354_RussianDollEnvelopes sol = new LC0354_RussianDollEnvelopes();
        System.out.println(sol.maxEnvelopes(new int[][]{{5,4},{6,4},{6,7},{2,3}})); // 3
    }
}
""")
    ],
    2: [
        ("LC0464_CanIWin.java", "LC0464 Can I Win", """import java.util.*;

/**
 * Problem: 464. Can I Win
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Bit Manipulation, Memoization, Game Theory
 *
 * Algorithm:
 * Minimax Game DP memoizing used-number bitmask against remaining target total.
 *
 * Time Complexity: O(2^N * N)
 * Space Complexity: O(2^N)
 */
public class LC0464_CanIWin {
    public boolean canIWin(int maxChoosableInteger, int desiredTotal) {
        if (desiredTotal <= 0) return true;
        if (maxChoosableInteger * (maxChoosableInteger + 1) / 2 < desiredTotal) return false;
        return dfs(maxChoosableInteger, desiredTotal, 0, new HashMap<>());
    }

    private boolean dfs(int maxN, int rem, int mask, Map<Integer, Boolean> memo) {
        if (memo.containsKey(mask)) return memo.get(mask);
        for (int i = 1; i <= maxN; i++) {
            int bit = 1 << (i - 1);
            if ((mask & bit) == 0) {
                if (i >= rem || !dfs(maxN, rem - i, mask | bit, memo)) {
                    memo.put(mask, true);
                    return true;
                }
            }
        }
        memo.put(mask, false);
        return false;
    }

    public static void main(String[] args) {
        LC0464_CanIWin sol = new LC0464_CanIWin();
        System.out.println(sol.canIWin(10, 11)); // false
    }
}
"""),
        ("LC0486_PredictTheWinner.java", "LC0486 Predict the Winner", """/**
 * Problem: 486. Predict the Winner
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming, Recursion, Game Theory
 *
 * Algorithm:
 * Zero-sum interval DP storing maximum net score lead dp[i][j] achievable by active player over nums[i..j].
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0486_PredictTheWinner {
    public boolean predictTheWinner(int[] nums) {
        int n = nums.length;
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = nums[i];
            for (int j = i + 1; j < n; j++) {
                dp[i][j] = Math.max(nums[i] - dp[i + 1][j], nums[j] - dp[i][j - 1]);
            }
        }
        return dp[0][n - 1] >= 0;
    }

    public static void main(String[] args) {
        LC0486_PredictTheWinner sol = new LC0486_PredictTheWinner();
        System.out.println(sol.predictTheWinner(new int[]{1, 5, 233, 7})); // true
    }
}
"""),
        ("LC0514_FreedomTrail.java", "LC0514 Freedom Trail", """import java.util.*;

/**
 * Problem: 514. Freedom Trail
 * Difficulty: Hard
 * Category: String, Dynamic Programming, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Bottom-up DP over key index and current ring alignment computing min circular distance across matching letters.
 *
 * Time Complexity: O(K * R^2)
 * Space Complexity: O(K * R)
 */
public class LC0514_FreedomTrail {
    public int findRotateSteps(String ring, String key) {
        int rLen = ring.length(), kLen = key.length();
        int[][] dp = new int[kLen + 1][rLen];
        for (int k = kLen - 1; k >= 0; k--) {
            for (int cur = 0; cur < rLen; cur++) {
                dp[k][cur] = Integer.MAX_VALUE;
                for (int next = 0; next < rLen; next++) {
                    if (ring.charAt(next) == key.charAt(k)) {
                        int diff = Math.abs(cur - next);
                        int step = Math.min(diff, rLen - diff) + 1;
                        dp[k][cur] = Math.min(dp[k][cur], step + dp[k + 1][next]);
                    }
                }
            }
        }
        return dp[0][0];
    }

    public static void main(String[] args) {
        LC0514_FreedomTrail sol = new LC0514_FreedomTrail();
        System.out.println(sol.findRotateSteps("godding", "gd")); // 4
    }
}
"""),
        ("LC0546_RemoveBoxes.java", "LC0546 Remove Boxes", """/**
 * Problem: 546. Remove Boxes
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Memoization
 *
 * Algorithm:
 * 3D interval memoization dp[l][r][k] where k consecutive boxes equal boxes[l] attach to the left of range [l..r].
 *
 * Time Complexity: O(N^4)
 * Space Complexity: O(N^3)
 */
public class LC0546_RemoveBoxes {
    public int removeBoxes(int[] boxes) {
        int n = boxes.length;
        return dfs(boxes, 0, n - 1, 0, new int[n][n][n]);
    }

    private int dfs(int[] b, int l, int r, int k, int[][][] memo) {
        if (l > r) return 0;
        while (l < r && b[l] == b[l + 1]) { l++; k++; }
        if (memo[l][r][k] != 0) return memo[l][r][k];
        int res = (k + 1) * (k + 1) + dfs(b, l + 1, r, 0, memo);
        for (int m = l + 1; m <= r; m++) {
            if (b[m] == b[l]) res = Math.max(res, dfs(b, l + 1, m - 1, 0, memo) + dfs(b, m, r, k + 1, memo));
        }
        return memo[l][r][k] = res;
    }

    public static void main(String[] args) {
        LC0546_RemoveBoxes sol = new LC0546_RemoveBoxes();
        System.out.println(sol.removeBoxes(new int[]{1,3,2,2,2,3,4,3,1})); // 23
    }
}
"""),
        ("LC0576_OutOfBoundaryPaths.java", "LC0576 Out of Boundary Paths", """/**
 * Problem: 576. Out of Boundary Paths
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Step-by-step 2D grid path count propagation accumulating exits outside [0..m) x [0..n).
 *
 * Time Complexity: O(K * M * N)
 * Space Complexity: O(M * N)
 */
public class LC0576_OutOfBoundaryPaths {
    public int findPaths(int m, int n, int maxMove, int startRow, int startColumn) {
        long mod = 1_000_000_007L, out = 0;
        long[][] dp = new long[m][n];
        dp[startRow][startColumn] = 1;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        for (int mv = 0; mv < maxMove; mv++) {
            long[][] next = new long[m][n];
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) {
                    if (dp[r][c] == 0) continue;
                    for (int[] d : dirs) {
                        int nr = r + d[0], nc = c + d[1];
                        if (nr < 0 || nr >= m || nc < 0 || nc >= n) out = (out + dp[r][c]) % mod;
                        else next[nr][nc] = (next[nr][nc] + dp[r][c]) % mod;
                    }
                }
            }
            dp = next;
        }
        return (int) out;
    }

    public static void main(String[] args) {
        LC0576_OutOfBoundaryPaths sol = new LC0576_OutOfBoundaryPaths();
        System.out.println(sol.findPaths(2, 2, 2, 0, 0)); // 6
    }
}
"""),
        ("LC0639_DecodeWaysII.java", "LC0639 Decode Ways II", """/**
 * Problem: 639. Decode Ways II
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Constant-space 1D DP handling single-digit and two-digit '*' wildcard multiplicities modulo 10^9 + 7.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0639_DecodeWaysII {
    public int numDecodings(String s) {
        long mod = 1_000_000_007L;
        long prev2 = 1, prev1 = s.charAt(0) == '*' ? 9 : (s.charAt(0) == '0' ? 0 : 1);
        for (int i = 1; i < s.length(); i++) {
            char c = s.charAt(i), p = s.charAt(i - 1);
            long single = c == '*' ? 9 : (c == '0' ? 0 : 1);
            long pair = 0;
            if (p == '*' && c == '*') pair = 15;
            else if (p == '*') pair = (c <= '6') ? 2 : 1;
            else if (c == '*') pair = (p == '1') ? 9 : (p == '2' ? 6 : 0);
            else {
                int val = (p - '0') * 10 + (c - '0');
                if (val >= 10 && val <= 26) pair = 1;
            }
            long cur = (single * prev1 + pair * prev2) % mod;
            prev2 = prev1; prev1 = cur;
        }
        return (int) prev1;
    }

    public static void main(String[] args) {
        LC0639_DecodeWaysII sol = new LC0639_DecodeWaysII();
        System.out.println(sol.numDecodings("1*")); // 18
    }
}
""")
    ],
    3: [
        ("LC0664_StrangePrinter.java", "LC0664 Strange Printer", """/**
 * Problem: 664. Strange Printer
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Interval DP minimizing turns over s[i..j]; merge print turn whenever s[i] == s[k].
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC0664_StrangePrinter {
    public int strangePrinter(String s) {
        int n = s.length();
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                dp[i][j] = dp[i][j - 1] + 1;
                for (int k = i; k < j; k++) {
                    if (s.charAt(k) == s.charAt(j)) {
                        int left = dp[i][k], right = (k + 1 <= j - 1) ? dp[k + 1][j - 1] : 0;
                        dp[i][j] = Math.min(dp[i][j], left + right);
                    }
                }
            }
        }
        return dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC0664_StrangePrinter sol = new LC0664_StrangePrinter();
        System.out.println(sol.strangePrinter("aba")); // 2
    }
}
"""),
        ("LC0688_KnightProbabilityChessboard.java", "LC0688 Knight Probability in Chessboard", """/**
 * Problem: 688. Knight Probability in Chessboard
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Propagate survival probability across 8 knight moves over k iterations inside an n x n board.
 *
 * Time Complexity: O(K * N^2)
 * Space Complexity: O(N^2)
 */
public class LC0688_KnightProbabilityChessboard {
    public double knightProbability(int n, int k, int row, int column) {
        double[][] dp = new double[n][n];
        dp[row][column] = 1.0;
        int[][] moves = {{-2,-1},{-2,1},{-1,-2},{-1,2},{1,-2},{1,2},{2,-1},{2,1}};
        for (int step = 0; step < k; step++) {
            double[][] next = new double[n][n];
            for (int r = 0; r < n; r++) {
                for (int c = 0; c < n; c++) {
                    if (dp[r][c] == 0) continue;
                    for (int[] m : moves) {
                        int nr = r + m[0], nc = c + m[1];
                        if (nr >= 0 && nr < n && nc >= 0 && nc < n) next[nr][nc] += dp[r][c] / 8.0;
                    }
                }
            }
            dp = next;
        }
        double ans = 0;
        for (double[] r : dp) for (double v : r) ans += v;
        return ans;
    }

    public static void main(String[] args) {
        LC0688_KnightProbabilityChessboard sol = new LC0688_KnightProbabilityChessboard();
        System.out.println(sol.knightProbability(3, 2, 0, 0)); // 0.0625
    }
}
"""),
        ("LC0698_PartitionKEqualSumSubsets.java", "LC0698 Partition to K Equal Sum Subsets", """import java.util.*;

/**
 * Problem: 698. Partition to K Equal Sum Subsets
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Backtracking, Bitmask
 *
 * Algorithm:
 * Sort descending and assign elements into k equal-target buckets skipping duplicate empty-bucket symmetries.
 *
 * Time Complexity: O(K^N)
 * Space Complexity: O(N)
 */
public class LC0698_PartitionKEqualSumSubsets {
    public boolean canPartitionKSubsets(int[] nums, int k) {
        int sum = 0;
        for (int n : nums) sum += n;
        if (sum % k != 0) return false;
        Arrays.sort(nums);
        int target = sum / k;
        if (nums[nums.length - 1] > target) return false;
        return dfs(nums, nums.length - 1, new int[k], target);
    }

    private boolean dfs(int[] nums, int idx, int[] buckets, int target) {
        if (idx < 0) return true;
        for (int i = 0; i < buckets.length; i++) {
            if (buckets[i] + nums[idx] <= target) {
                buckets[i] += nums[idx];
                if (dfs(nums, idx - 1, buckets, target)) return true;
                buckets[i] -= nums[idx];
            }
            if (buckets[i] == 0) break;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0698_PartitionKEqualSumSubsets sol = new LC0698_PartitionKEqualSumSubsets();
        System.out.println(sol.canPartitionKSubsets(new int[]{4,3,2,3,5,2,1}, 4)); // true
    }
}
"""),
        ("LC0718_MaxLengthRepeatedSubarray.java", "LC0718 Maximum Length of Repeated Subarray", """/**
 * Problem: 718. Maximum Length of Repeated Subarray
 * Difficulty: Medium
 * Category: Array, Binary Search, Dynamic Programming, Sliding Window
 *
 * Algorithm:
 * 2D DP matching longest common suffix across nums1[0..i-1] and nums2[0..j-1].
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0718_MaxLengthRepeatedSubarray {
    public int findLength(int[] nums1, int[] nums2) {
        int m = nums1.length, n = nums2.length, best = 0;
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (nums1[i - 1] == nums2[j - 1]) {
                    dp[i][j] = dp[i - 1][j - 1] + 1;
                    best = Math.max(best, dp[i][j]);
                }
            }
        }
        return best;
    }

    public static void main(String[] args) {
        LC0718_MaxLengthRepeatedSubarray sol = new LC0718_MaxLengthRepeatedSubarray();
        System.out.println(sol.findLength(new int[]{1,2,3,2,1}, new int[]{3,2,1,4,7})); // 3
    }
}
"""),
        ("LC0741_CherryPickup.java", "LC0741 Cherry Pickup", """import java.util.*;

/**
 * Problem: 741. Cherry Pickup
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Two-person synchronized top-down DP tracking (r1, c1, r2) with c2 = r1 + c1 - r2 from (0,0) to (n-1,n-1).
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^3)
 */
public class LC0741_CherryPickup {
    public int cherryPickup(int[][] grid) {
        int n = grid.length;
        int[][][] memo = new int[n][n][n];
        for (int[][] a : memo) for (int[] b : a) Arrays.fill(b, Integer.MIN_VALUE);
        return Math.max(0, dfs(grid, 0, 0, 0, memo));
    }

    private int dfs(int[][] g, int r1, int c1, int r2, int[][][] memo) {
        int n = g.length, c2 = r1 + c1 - r2;
        if (r1 >= n || c1 >= n || r2 >= n || c2 >= n || g[r1][c1] == -1 || g[r2][c2] == -1) return -999999;
        if (r1 == n - 1 && c1 == n - 1) return g[r1][c1];
        if (memo[r1][c1][r2] != Integer.MIN_VALUE) return memo[r1][c1][r2];
        int res = g[r1][c1] + (r1 == r2 ? 0 : g[r2][c2]);
        int bestNext = Math.max(Math.max(dfs(g, r1 + 1, c1, r2 + 1, memo), dfs(g, r1, c1 + 1, r2, memo)),
                                Math.max(dfs(g, r1 + 1, c1, r2, memo), dfs(g, r1, c1 + 1, r2 + 1, memo)));
        return memo[r1][c1][r2] = res + bestNext;
    }

    public static void main(String[] args) {
        LC0741_CherryPickup sol = new LC0741_CherryPickup();
        System.out.println(sol.cherryPickup(new int[][]{{0,1,-1},{1,0,-1},{1,1,1}})); // 5
    }
}
"""),
        ("LC0808_SoupServings.java", "LC0808 Soup Servings", """/**
 * Problem: 808. Soup Servings
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Probability and Statistics
 *
 * Algorithm:
 * Scale servings by 25ml units; return 1.0 early above n >= 4800 and compute memoized 2D probability otherwise.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0808_SoupServings {
    public double soupServings(int n) {
        if (n >= 4800) return 1.0;
        int m = (n + 24) / 25;
        return dfs(m, m, new Double[m + 1][m + 1]);
    }

    private double dfs(int a, int b, Double[][] memo) {
        if (a <= 0 && b <= 0) return 0.5;
        if (a <= 0) return 1.0;
        if (b <= 0) return 0.0;
        if (memo[a][b] != null) return memo[a][b];
        return memo[a][b] = 0.25 * (dfs(a - 4, b, memo) + dfs(a - 3, b - 1, memo) + dfs(a - 2, b - 2, memo) + dfs(a - 1, b - 3, memo));
    }

    public static void main(String[] args) {
        LC0808_SoupServings sol = new LC0808_SoupServings();
        System.out.println(sol.soupServings(50)); // 0.625
    }
}
""")
    ],
    4: [
        ("LC0837_New21Game.java", "LC0837 New 21 Game", """/**
 * Problem: 837. New 21 Game
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Sliding Window, Probability
 *
 * Algorithm:
 * Sliding-window prefix probability over [i - maxPts, i - 1] accumulating draw states < k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0837_New21Game {
    public double new21Game(int n, int k, int maxPts) {
        if (k == 0 || n >= k - 1 + maxPts) return 1.0;
        double[] dp = new double[n + 1];
        dp[0] = 1.0;
        double winSum = 1.0, ans = 0.0;
        for (int i = 1; i <= n; i++) {
            dp[i] = winSum / maxPts;
            if (i < k) winSum += dp[i];
            else ans += dp[i];
            if (i - maxPts >= 0) winSum -= dp[i - maxPts];
        }
        return ans;
    }

    public static void main(String[] args) {
        LC0837_New21Game sol = new LC0837_New21Game();
        System.out.println(sol.new21Game(10, 1, 10)); // 1.0
    }
}
"""),
        ("LC0873_LengthLongestFibonacciSubseq.java", "LC0873 Length of Longest Fibonacci Subsequence", """import java.util.*;

/**
 * Problem: 873. Length of Longest Fibonacci Subsequence
 * Difficulty: Medium
 * Category: Array, Hash Table, Dynamic Programming
 *
 * Algorithm:
 * Value-to-index map + 2D DP dp[i][j] extending fibonacci chain (arr[j] - arr[i], arr[i], arr[j]).
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0873_LengthLongestFibonacciSubseq {
    public int lenLongestFibSubseq(int[] arr) {
        int n = arr.length, best = 0;
        Map<Integer, Integer> idx = new HashMap<>();
        for (int i = 0; i < n; i++) idx.put(arr[i], i);
        int[][] dp = new int[n][n];
        for (int j = 0; j < n; j++) {
            for (int i = 0; i < j; i++) {
                int prevVal = arr[j] - arr[i];
                Integer k = idx.get(prevVal);
                if (k != null && k < i) {
                    dp[i][j] = (dp[k][i] == 0 ? 2 : dp[k][i]) + 1;
                    best = Math.max(best, dp[i][j]);
                }
            }
        }
        return best >= 3 ? best : 0;
    }

    public static void main(String[] args) {
        LC0873_LengthLongestFibonacciSubseq sol = new LC0873_LengthLongestFibonacciSubseq();
        System.out.println(sol.lenLongestFibSubseq(new int[]{1,2,3,4,5,6,7,8})); // 5
    }
}
"""),
        ("LC0877_StoneGame.java", "LC0877 Stone Game", """/**
 * Problem: 877. Stone Game
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming, Game Theory
 *
 * Algorithm:
 * Minimax interval DP proving Alice can always force parity dominance over odd/even piles.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0877_StoneGame {
    public boolean stoneGame(int[] piles) {
        int n = piles.length;
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = piles[i];
            for (int j = i + 1; j < n; j++) {
                dp[i][j] = Math.max(piles[i] - dp[i + 1][j], piles[j] - dp[i][j - 1]);
            }
        }
        return dp[0][n - 1] > 0;
    }

    public static void main(String[] args) {
        LC0877_StoneGame sol = new LC0877_StoneGame();
        System.out.println(sol.stoneGame(new int[]{5, 3, 4, 5})); // true
    }
}
"""),
        ("LC0902_NumbersAtMostNGivenDigitSet.java", "LC0902 Numbers At Most N Given Digit Set", """/**
 * Problem: 902. Numbers At Most N Given Digit Set
 * Difficulty: Hard
 * Category: Array, Math, String, Binary Search, Dynamic Programming
 *
 * Algorithm:
 * Digit DP summing strictly shorter-length combinations plus tight prefix-matched digit counts.
 *
 * Time Complexity: O(K * D)
 * Space Complexity: O(K)
 */
public class LC0902_NumbersAtMostNGivenDigitSet {
    public int atMostNGivenDigitSet(String[] digits, int n) {
        String s = String.valueOf(n);
        int k = s.length(), d = digits.length, total = 0;
        for (int len = 1; len < k; len++) total += (int) Math.pow(d, len);
        for (int i = 0; i < k; i++) {
            boolean hasSame = false;
            for (String dig : digits) {
                if (dig.charAt(0) < s.charAt(i)) total += (int) Math.pow(d, k - 1 - i);
                else if (dig.charAt(0) == s.charAt(i)) hasSame = true;
            }
            if (!hasSame) return total;
        }
        return total + 1;
    }

    public static void main(String[] args) {
        LC0902_NumbersAtMostNGivenDigitSet sol = new LC0902_NumbersAtMostNGivenDigitSet();
        System.out.println(sol.atMostNGivenDigitSet(new String[]{"1","3","5","7"}, 100)); // 20
    }
}
"""),
        ("LC0920_NumberOfMusicPlaylists.java", "LC0920 Number of Music Playlists", """/**
 * Problem: 920. Number of Music Playlists
 * Difficulty: Hard
 * Category: Math, Dynamic Programming, Combinatorics
 *
 * Algorithm:
 * 2D DP dp[i][j] = playlists of length i using j unique songs introducing a new song or replaying after k gap.
 *
 * Time Complexity: O(G * N)
 * Space Complexity: O(G * N)
 */
public class LC0920_NumberOfMusicPlaylists {
    public int numMusicPlaylists(int n, int goal, int k) {
        long mod = 1_000_000_007L;
        long[][] dp = new long[goal + 1][n + 1];
        dp[0][0] = 1;
        for (int i = 1; i <= goal; i++) {
            for (int j = 1; j <= n; j++) {
                dp[i][j] = (dp[i - 1][j - 1] * (n - j + 1)) % mod;
                if (j > k) dp[i][j] = (dp[i][j] + dp[i - 1][j] * (j - k)) % mod;
            }
        }
        return (int) dp[goal][n];
    }

    public static void main(String[] args) {
        LC0920_NumberOfMusicPlaylists sol = new LC0920_NumberOfMusicPlaylists();
        System.out.println(sol.numMusicPlaylists(3, 3, 1)); // 6
    }
}
"""),
        ("LC0935_KnightDialer.java", "LC0935 Knight Dialer", """import java.util.*;

/**
 * Problem: 935. Knight Dialer
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Sparse transition DP across keypad digits 0..9 iterated n - 1 hops modulo 10^9 + 7.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0935_KnightDialer {
    public int knightDialer(int n) {
        long mod = 1_000_000_007L;
        int[][] moves = {{4,6},{6,8},{7,9},{4,8},{0,3,9},{},{0,1,7},{2,6},{1,3},{2,4}};
        long[] dp = new long[10];
        Arrays.fill(dp, 1);
        for (int hop = 1; hop < n; hop++) {
            long[] next = new long[10];
            for (int d = 0; d < 10; d++) {
                for (int nb : moves[d]) next[nb] = (next[nb] + dp[d]) % mod;
            }
            dp = next;
        }
        long sum = 0;
        for (long v : dp) sum = (sum + v) % mod;
        return (int) sum;
    }

    public static void main(String[] args) {
        LC0935_KnightDialer sol = new LC0935_KnightDialer();
        System.out.println(sol.knightDialer(2)); // 20
    }
}
""")
    ],
    5: [
        ("LC0940_DistinctSubsequencesII.java", "LC0940 Distinct Subsequences II", """/**
 * Problem: 940. Distinct Subsequences II
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Track subsequence counts ending in each character 'a'..'z'; appending c sets ends[c] = (total + 1) % MOD.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0940_DistinctSubsequencesII {
    public int distinctSubseqII(String s) {
        long mod = 1_000_000_007L, total = 0;
        long[] ends = new long[26];
        for (char c : s.toCharArray()) {
            long prev = ends[c - 'a'];
            ends[c - 'a'] = (total + 1) % mod;
            total = (total + ends[c - 'a'] - prev + mod) % mod;
        }
        return (int) total;
    }

    public static void main(String[] args) {
        LC0940_DistinctSubsequencesII sol = new LC0940_DistinctSubsequencesII();
        System.out.println(sol.distinctSubseqII("abc")); // 7
    }
}
"""),
        ("LC0960_DeleteColumnsMakeSortedIII.java", "LC0960 Delete Columns to Make Sorted III", """import java.util.*;

/**
 * Problem: 960. Delete Columns to Make Sorted III
 * Difficulty: Hard
 * Category: Array, String, Dynamic Programming
 *
 * Algorithm:
 * Longest Increasing Subsequence over column indices where column j <= column i across all rows.
 *
 * Time Complexity: O(M * N^2)
 * Space Complexity: O(N)
 */
public class LC0960_DeleteColumnsMakeSortedIII {
    public int minDeletionSize(String[] strs) {
        int n = strs[0].length(), bestKeep = 1;
        int[] dp = new int[n];
        Arrays.fill(dp, 1);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                boolean ok = true;
                for (String s : strs) if (s.charAt(j) > s.charAt(i)) { ok = false; break; }
                if (ok) dp[i] = Math.max(dp[i], dp[j] + 1);
            }
            bestKeep = Math.max(bestKeep, dp[i]);
        }
        return n - bestKeep;
    }

    public static void main(String[] args) {
        LC0960_DeleteColumnsMakeSortedIII sol = new LC0960_DeleteColumnsMakeSortedIII();
        System.out.println(sol.minDeletionSize(new String[]{"babca","bbazb"})); // 3
    }
}
"""),
        ("LC1000_MinimumCostToMergeStones.java", "LC1000 Minimum Cost to Merge Stones", """/**
 * Problem: 1000. Minimum Cost to Merge Stones
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Prefix Sum
 *
 * Algorithm:
 * Interval DP stepping k - 1 splits adding range sum whenever (j - i) % (k - 1) == 0.
 *
 * Time Complexity: O(N^3 / K)
 * Space Complexity: O(N^2)
 */
public class LC1000_MinimumCostToMergeStones {
    public int mergeStones(int[] stones, int k) {
        int n = stones.length;
        if ((n - 1) % (k - 1) != 0) return -1;
        int[] pref = new int[n + 1];
        for (int i = 0; i < n; i++) pref[i + 1] = pref[i] + stones[i];
        int[][] dp = new int[n][n];
        for (int len = k; len <= n; len++) {
            for (int i = 0; i + len <= n; i++) {
                int j = i + len - 1;
                dp[i][j] = Integer.MAX_VALUE;
                for (int m = i; m < j; m += k - 1) {
                    dp[i][j] = Math.min(dp[i][j], dp[i][m] + dp[m + 1][j]);
                }
                if ((j - i) % (k - 1) == 0) dp[i][j] += pref[j + 1] - pref[i];
            }
        }
        return dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC1000_MinimumCostToMergeStones sol = new LC1000_MinimumCostToMergeStones();
        System.out.println(sol.mergeStones(new int[]{3,2,4,1}, 2)); // 20
    }
}
"""),
        ("LC1025_DivisorGame.java", "LC1025 Divisor Game", """/**
 * Problem: 1025. Divisor Game
 * Difficulty: Easy
 * Category: Math, Dynamic Programming, Brainteaser, Game Theory
 *
 * Algorithm:
 * Game parity DP confirming Alice wins iff initial integer n is even.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC1025_DivisorGame {
    public boolean divisorGame(int n) {
        return (n & 1) == 0;
    }

    public static void main(String[] args) {
        LC1025_DivisorGame sol = new LC1025_DivisorGame();
        System.out.println(sol.divisorGame(2)); // true
        System.out.println(sol.divisorGame(3)); // false
    }
}
"""),
        ("LC1035_UncrossedLines.java", "LC1035 Uncrossed Lines", """/**
 * Problem: 1035. Uncrossed Lines
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Exact Longest Common Subsequence 2D DP across nums1 and nums2.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1035_UncrossedLines {
    public int maxUncrossedLines(int[] nums1, int[] nums2) {
        int m = nums1.length, n = nums2.length;
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++)
            for (int j = 1; j <= n; j++)
                dp[i][j] = (nums1[i - 1] == nums2[j - 1])
                    ? dp[i - 1][j - 1] + 1
                    : Math.max(dp[i - 1][j], dp[i][j - 1]);
        return dp[m][n];
    }

    public static void main(String[] args) {
        LC1035_UncrossedLines sol = new LC1035_UncrossedLines();
        System.out.println(sol.maxUncrossedLines(new int[]{1,4,2}, new int[]{1,2,4})); // 2
    }
}
"""),
        ("LC1039_MinScoreTriangulationPolygon.java", "LC1039 Minimum Score Triangulation of Polygon", """/**
 * Problem: 1039. Minimum Score Triangulation of Polygon
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Interval DP choosing apex vertex k between polygon base (i, j) minimizing triangle score sums.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC1039_MinScoreTriangulationPolygon {
    public int minScoreTriangulation(int[] values) {
        int n = values.length;
        int[][] dp = new int[n][n];
        for (int len = 3; len <= n; len++) {
            for (int i = 0; i + len - 1 < n; i++) {
                int j = i + len - 1;
                dp[i][j] = Integer.MAX_VALUE;
                for (int k = i + 1; k < j; k++) {
                    dp[i][j] = Math.min(dp[i][j], dp[i][k] + dp[k][j] + values[i] * values[k] * values[j]);
                }
            }
        }
        return dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC1039_MinScoreTriangulationPolygon sol = new LC1039_MinScoreTriangulationPolygon();
        System.out.println(sol.minScoreTriangulation(new int[]{1, 2, 3})); // 6
    }
}
""")
    ],
    6: [
        ("LC1092_ShortestCommonSupersequence.java", "LC1092 Shortest Common Supersequence", """/**
 * Problem: 1092. Shortest Common Supersequence
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Compute LCS DP table first, then backtrack emitting shared LCS characters once and unshared prefixes sequentially.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1092_ShortestCommonSupersequence {
    public String shortestCommonSupersequence(String str1, String str2) {
        int m = str1.length(), n = str2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++)
            for (int j = 1; j <= n; j++)
                dp[i][j] = (str1.charAt(i - 1) == str2.charAt(j - 1))
                    ? dp[i - 1][j - 1] + 1
                    : Math.max(dp[i - 1][j], dp[i][j - 1]);

        StringBuilder sb = new StringBuilder();
        int i = m, j = n;
        while (i > 0 && j > 0) {
            if (str1.charAt(i - 1) == str2.charAt(j - 1)) { sb.append(str1.charAt(i - 1)); i--; j--; }
            else if (dp[i - 1][j] > dp[i][j - 1]) sb.append(str1.charAt(--i));
            else sb.append(str2.charAt(--j));
        }
        while (i > 0) sb.append(str1.charAt(--i));
        while (j > 0) sb.append(str2.charAt(--j));
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC1092_ShortestCommonSupersequence sol = new LC1092_ShortestCommonSupersequence();
        System.out.println(sol.shortestCommonSupersequence("abac", "cab")); // cabac
    }
}
"""),
        ("LC1130_MinCostTreeFromLeafValues.java", "LC1130 Minimum Cost Tree From Leaf Values", """import java.util.*;

/**
 * Problem: 1130. Minimum Cost Tree From Leaf Values
 * Difficulty: Medium
 * Category: Dynamic Programming, Stack, Greedy, Monotonic Stack
 *
 * Algorithm:
 * Monotonic decreasing stack eliminates local valleys by multiplying each valley with its smaller neighbor.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1130_MinCostTreeFromLeafValues {
    public int mctFromLeafValues(int[] arr) {
        Deque<Integer> st = new ArrayDeque<>();
        st.push(Integer.MAX_VALUE);
        int cost = 0;
        for (int v : arr) {
            while (st.peek() <= v) {
                int mid = st.pop();
                cost += mid * Math.min(st.peek(), v);
            }
            st.push(v);
        }
        while (st.size() > 2) cost += st.pop() * st.peek();
        return cost;
    }

    public static void main(String[] args) {
        LC1130_MinCostTreeFromLeafValues sol = new LC1130_MinCostTreeFromLeafValues();
        System.out.println(sol.mctFromLeafValues(new int[]{6, 2, 4})); // 32
    }
}
"""),
        ("LC1140_StoneGameII.java", "LC1140 Stone Game II", """/**
 * Problem: 1140. Stone Game II
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming, Prefix Sum, Game Theory
 *
 * Algorithm:
 * Suffix-sum minimax DP dp[i][m] picking optimal x in [1, 2m] leaving opponent minimum subgame stones.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N^2)
 */
public class LC1140_StoneGameII {
    public int stoneGameII(int[] piles) {
        int n = piles.length;
        int[] suffix = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suffix[i] = suffix[i + 1] + piles[i];
        int[][] dp = new int[n][n + 1];
        for (int i = n - 1; i >= 0; i--) {
            for (int m = 1; m <= n; m++) {
                if (i + 2 * m >= n) dp[i][m] = suffix[i];
                else {
                    for (int x = 1; x <= 2 * m; x++) {
                        dp[i][m] = Math.max(dp[i][m], suffix[i] - dp[i + x][Math.min(n, Math.max(m, x))]);
                    }
                }
            }
        }
        return dp[0][1];
    }

    public static void main(String[] args) {
        LC1140_StoneGameII sol = new LC1140_StoneGameII();
        System.out.println(sol.stoneGameII(new int[]{2,7,9,4,4})); // 10
    }
}
"""),
        ("LC1155_NumberOfDiceRollsTarget.java", "LC1155 Number of Dice Rolls With Target Sum", """/**
 * Problem: 1155. Number of Dice Rolls With Target Sum
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * 1D rolling DP accumulating die faces 1..k for n consecutive dice modulo 10^9 + 7.
 *
 * Time Complexity: O(N * K * T)
 * Space Complexity: O(T)
 */
public class LC1155_NumberOfDiceRollsTarget {
    public int numRollsToTarget(int n, int k, int target) {
        long mod = 1_000_000_007L;
        long[] dp = new long[target + 1];
        dp[0] = 1;
        for (int die = 0; die < n; die++) {
            long[] next = new long[target + 1];
            for (int s = 1; s <= target; s++) {
                for (int face = 1; face <= k && face <= s; face++) {
                    next[s] = (next[s] + dp[s - face]) % mod;
                }
            }
            dp = next;
        }
        return (int) dp[target];
    }

    public static void main(String[] args) {
        LC1155_NumberOfDiceRollsTarget sol = new LC1155_NumberOfDiceRollsTarget();
        System.out.println(sol.numRollsToTarget(2, 6, 7)); // 6
    }
}
"""),
        ("LC1220_CountVowelsPermutation.java", "LC1220 Count Vowels Permutation", """/**
 * Problem: 1220. Count Vowels Permutation
 * Difficulty: Hard
 * Category: Dynamic Programming
 *
 * Algorithm:
 * 5-state finite automaton counting transitions among {a, e, i, o, u} across length n.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1220_CountVowelsPermutation {
    public int countVowelPermutation(int n) {
        long mod = 1_000_000_007L;
        long a = 1, e = 1, i = 1, o = 1, u = 1;
        for (int step = 1; step < n; step++) {
            long na = (e + i + u) % mod;
            long ne = (a + i) % mod;
            long ni = (e + o) % mod;
            long no = i;
            long nu = (i + o) % mod;
            a = na; e = ne; i = ni; o = no; u = nu;
        }
        return (int) ((a + e + i + o + u) % mod);
    }

    public static void main(String[] args) {
        LC1220_CountVowelsPermutation sol = new LC1220_CountVowelsPermutation();
        System.out.println(sol.countVowelPermutation(2)); // 10
    }
}
"""),
        ("LC1262_GreatestSumDivisibleByThree.java", "LC1262 Greatest Sum Divisible by Three", """import java.util.*;

/**
 * Problem: 1262. Greatest Sum Divisible by Three
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy, Sorting
 *
 * Algorithm:
 * 3-remainder DP tracking max achievable sum for modulo 0, 1, and 2 buckets.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1262_GreatestSumDivisibleByThree {
    public int maxSumDivThree(int[] nums) {
        int[] dp = {0, Integer.MIN_VALUE, Integer.MIN_VALUE};
        for (int n : nums) {
            int[] next = dp.clone();
            for (int r = 0; r < 3; r++) {
                if (dp[r] != Integer.MIN_VALUE) {
                    int nr = (r + n) % 3;
                    next[nr] = Math.max(next[nr], dp[r] + n);
                }
            }
            dp = next;
        }
        return dp[0];
    }

    public static void main(String[] args) {
        LC1262_GreatestSumDivisibleByThree sol = new LC1262_GreatestSumDivisibleByThree();
        System.out.println(sol.maxSumDivThree(new int[]{3,6,5,1,8})); // 18
    }
}
""")
    ],
    7: [
        ("LC1277_CountSquareSubmatrices.java", "LC1277 Count Square Submatrices with All Ones", """/**
 * Problem: 1277. Count Square Submatrices with All Ones
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Largest square side at (r, c) directly counts total all-ones squares anchored at bottom-right corner (r, c).
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(1)
 */
public class LC1277_CountSquareSubmatrices {
    public int countSquares(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length, total = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (matrix[r][c] == 1 && r > 0 && c > 0) {
                    matrix[r][c] += Math.min(matrix[r - 1][c - 1], Math.min(matrix[r - 1][c], matrix[r][c - 1]));
                }
                total += matrix[r][c];
            }
        }
        return total;
    }

    public static void main(String[] args) {
        LC1277_CountSquareSubmatrices sol = new LC1277_CountSquareSubmatrices();
        System.out.println(sol.countSquares(new int[][]{{0,1,1,1},{1,1,1,1},{0,1,1,1}})); // 15
    }
}
"""),
        ("LC1289_MinFallingPathSumII.java", "LC1289 Minimum Falling Path Sum II", """/**
 * Problem: 1289. Minimum Falling Path Sum II
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Maintain previous row's smallest and second-smallest column totals so transitions across N columns stay O(N^2).
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC1289_MinFallingPathSumII {
    public int minFallingPathSum(int[][] grid) {
        int n = grid.length, min1 = 0, min2 = 0, col1 = -1;
        for (int r = 0; r < n; r++) {
            int nMin1 = Integer.MAX_VALUE, nMin2 = Integer.MAX_VALUE, nCol1 = -1;
            for (int c = 0; c < n; c++) {
                int val = grid[r][c] + (c == col1 ? min2 : min1);
                if (val < nMin1) { nMin2 = nMin1; nMin1 = val; nCol1 = c; }
                else if (val < nMin2) nMin2 = val;
            }
            min1 = nMin1; min2 = nMin2; col1 = nCol1;
        }
        return min1;
    }

    public static void main(String[] args) {
        LC1289_MinFallingPathSumII sol = new LC1289_MinFallingPathSumII();
        System.out.println(sol.minFallingPathSum(new int[][]{{1,2,3},{4,5,6},{7,8,9}})); // 13
    }
}
"""),
        ("LC1312_MinInsertionsPalindrome.java", "LC1312 Minimum Insertion Steps to Make a String Palindrome", """/**
 * Problem: 1312. Minimum Insertion Steps to Make a String Palindrome
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Minimum insertions equals N - LPS(s) using interval palindrome subsequence DP.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC1312_MinInsertionsPalindrome {
    public int minInsertions(String s) {
        int n = s.length();
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                if (s.charAt(i) == s.charAt(j)) dp[i][j] = dp[i + 1][j - 1] + 2;
                else dp[i][j] = Math.max(dp[i + 1][j], dp[i][j - 1]);
            }
        }
        return n - dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC1312_MinInsertionsPalindrome sol = new LC1312_MinInsertionsPalindrome();
        System.out.println(sol.minInsertions("mbadm")); // 2
    }
}
"""),
        ("LC1326_MinTapsToWaterGarden.java", "LC1326 Minimum Number of Taps to Open to Water a Garden", """/**
 * Problem: 1326. Minimum Number of Taps to Open to Water a Garden
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Convert each tap interval to maxReach[left] jump array and apply greedy Jump Game II sweep across [0..n].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1326_MinTapsToWaterGarden {
    public int minTaps(int n, int[] ranges) {
        int[] reach = new int[n + 1];
        for (int i = 0; i <= n; i++) {
            int l = Math.max(0, i - ranges[i]), r = Math.min(n, i + ranges[i]);
            reach[l] = Math.max(reach[l], r);
        }
        int taps = 0, curEnd = 0, farthest = 0;
        for (int i = 0; i < n; i++) {
            farthest = Math.max(farthest, reach[i]);
            if (i == curEnd) {
                if (farthest <= i) return -1;
                taps++; curEnd = farthest;
            }
        }
        return taps;
    }

    public static void main(String[] args) {
        LC1326_MinTapsToWaterGarden sol = new LC1326_MinTapsToWaterGarden();
        System.out.println(sol.minTaps(5, new int[]{3,4,1,1,0,0})); // 1
    }
}
"""),
        ("LC1402_ReducingDishes.java", "LC1402 Reducing Dishes", """import java.util.*;

/**
 * Problem: 1402. Reducing Dishes
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Greedy, Sorting
 *
 * Algorithm:
 * Sort satisfaction descending and greedily add suffix dishes while running prefix sum remains positive.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1402_ReducingDishes {
    public int maxSatisfaction(int[] satisfaction) {
        Arrays.sort(satisfaction);
        int pref = 0, total = 0;
        for (int i = satisfaction.length - 1; i >= 0 && pref + satisfaction[i] > 0; i--) {
            pref += satisfaction[i];
            total += pref;
        }
        return total;
    }

    public static void main(String[] args) {
        LC1402_ReducingDishes sol = new LC1402_ReducingDishes();
        System.out.println(sol.maxSatisfaction(new int[]{-1,-8,0,5,-9})); // 14
    }
}
"""),
        ("LC1547_MinimumCostToCutAStick.java", "LC1547 Minimum Cost to Cut a Stick", """import java.util.*;

/**
 * Problem: 1547. Minimum Cost to Cut a Stick
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Sorting
 *
 * Algorithm:
 * Pad sorted cuts with 0 and n; interval DP evaluates first cut k inside (l, r) plus segment length cuts[r] - cuts[l].
 *
 * Time Complexity: O(C^3)
 * Space Complexity: O(C^2)
 */
public class LC1547_MinimumCostToCutAStick {
    public int minCost(int n, int[] cuts) {
        int m = cuts.length;
        int[] c = new int[m + 2];
        c[0] = 0; c[m + 1] = n;
        System.arraycopy(cuts, 0, c, 1, m);
        Arrays.sort(c);
        int[][] dp = new int[m + 2][m + 2];
        for (int len = 2; len < m + 2; len++) {
            for (int l = 0; l + len < m + 2; l++) {
                int r = l + len;
                dp[l][r] = Integer.MAX_VALUE;
                for (int k = l + 1; k < r; k++) {
                    dp[l][r] = Math.min(dp[l][r], (c[r] - c[l]) + dp[l][k] + dp[k][r]);
                }
            }
        }
        return dp[0][m + 1];
    }

    public static void main(String[] args) {
        LC1547_MinimumCostToCutAStick sol = new LC1547_MinimumCostToCutAStick();
        System.out.println(sol.minCost(7, new int[]{1, 3, 4, 5})); // 16
    }
}
""")
    ]
}

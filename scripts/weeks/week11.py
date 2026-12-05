WEEK_NUM = 11
WEEK_THEME = "Dynamic Programming I (1D & Knapsack)"

DAYS = {
    1: [
        ("LC0256_PaintHouse.java", "LC0256 Paint House", """/**
 * Problem: 256. Paint House
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Rolling 3-color state DP adding minimum of the other two prior house costs at each step.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0256_PaintHouse {
    public int minCost(int[][] costs) {
        int r = 0, g = 0, b = 0;
        for (int[] c : costs) {
            int nr = c[0] + Math.min(g, b);
            int ng = c[1] + Math.min(r, b);
            int nb = c[2] + Math.min(r, g);
            r = nr; g = ng; b = nb;
        }
        return Math.min(r, Math.min(g, b));
    }

    public static void main(String[] args) {
        LC0256_PaintHouse sol = new LC0256_PaintHouse();
        System.out.println(sol.minCost(new int[][]{{17,2,17},{16,16,5},{14,3,19}})); // 10
    }
}
"""),
        ("LC0265_PaintHouseII.java", "LC0265 Paint House II", """/**
 * Problem: 265. Paint House II
 * Difficulty: Hard
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Track only previous row minimum and second minimum color costs to transition k colors in O(N * K).
 *
 * Time Complexity: O(N * K)
 * Space Complexity: O(1)
 */
public class LC0265_PaintHouseII {
    public int minCostII(int[][] costs) {
        int n = costs.length, k = costs[0].length;
        int min1 = 0, min2 = 0, minColor = -1;
        for (int i = 0; i < n; i++) {
            int nMin1 = Integer.MAX_VALUE, nMin2 = Integer.MAX_VALUE, nColor = -1;
            for (int c = 0; c < k; c++) {
                int cost = costs[i][c] + (c == minColor ? min2 : min1);
                if (cost < nMin1) { nMin2 = nMin1; nMin1 = cost; nColor = c; }
                else if (cost < nMin2) nMin2 = cost;
            }
            min1 = nMin1; min2 = nMin2; minColor = nColor;
        }
        return min1;
    }

    public static void main(String[] args) {
        LC0265_PaintHouseII sol = new LC0265_PaintHouseII();
        System.out.println(sol.minCostII(new int[][]{{1,5,3},{2,9,4}})); // 5
    }
}
"""),
        ("LC0276_PaintFence.java", "LC0276 Paint Fence", """/**
 * Problem: 276. Paint Fence
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Linear recurrence tracking ways with last two posts same vs different colors.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0276_PaintFence {
    public int numWays(int n, int k) {
        if (n == 1) return k;
        int same = k, diff = k * (k - 1);
        for (int i = 3; i <= n; i++) {
            int nextSame = diff;
            int nextDiff = (same + diff) * (k - 1);
            same = nextSame; diff = nextDiff;
        }
        return same + diff;
    }

    public static void main(String[] args) {
        LC0276_PaintFence sol = new LC0276_PaintFence();
        System.out.println(sol.numWays(3, 2)); // 6
    }
}
"""),
        ("LC0337_HouseRobberIII.java", "LC0337 House Robber III", """/**
 * Problem: 337. House Robber III
 * Difficulty: Medium
 * Category: Dynamic Programming, Tree, Depth-First Search
 *
 * Algorithm:
 * Postorder tree DP returning int[]{skipCurrent, robCurrent} at every subtree root.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0337_HouseRobberIII {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int rob(TreeNode root) {
        int[] res = dfs(root);
        return Math.max(res[0], res[1]);
    }

    private int[] dfs(TreeNode n) {
        if (n == null) return new int[]{0, 0};
        int[] l = dfs(n.left), r = dfs(n.right);
        int skip = Math.max(l[0], l[1]) + Math.max(r[0], r[1]);
        int take = n.val + l[0] + r[0];
        return new int[]{skip, take};
    }

    public static void main(String[] args) {
        LC0337_HouseRobberIII sol = new LC0337_HouseRobberIII();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(2); r.right = new TreeNode(3);
        System.out.println(sol.rob(r)); // 5
    }
}
"""),
        ("LC0343_IntegerBreak.java", "LC0343 Integer Break", """/**
 * Problem: 343. Integer Break
 * Difficulty: Medium
 * Category: Math, Dynamic Programming
 *
 * Algorithm:
 * Break into factors of 3 whenever remaining > 4 to maximize integer partition product.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0343_IntegerBreak {
    public int integerBreak(int n) {
        if (n <= 3) return n - 1;
        int prod = 1;
        while (n > 4) { prod *= 3; n -= 3; }
        return prod * n;
    }

    public static void main(String[] args) {
        LC0343_IntegerBreak sol = new LC0343_IntegerBreak();
        System.out.println(sol.integerBreak(10)); // 36
    }
}
"""),
        ("LC0357_CountNumbersUniqueDigits.java", "LC0357 Count Numbers with Unique Digits", """/**
 * Problem: 357. Count Numbers with Unique Digits
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Backtracking
 *
 * Algorithm:
 * Permutations formula counting k-digit unique-digit integers for k = 1..n.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0357_CountNumbersUniqueDigits {
    public int countNumbersWithUniqueDigits(int n) {
        if (n == 0) return 1;
        int total = 10, avail = 9, cur = 9;
        for (int len = 2; len <= n && avail > 0; len++) {
            cur *= avail--;
            total += cur;
        }
        return total;
    }

    public static void main(String[] args) {
        LC0357_CountNumbersUniqueDigits sol = new LC0357_CountNumbersUniqueDigits();
        System.out.println(sol.countNumbersWithUniqueDigits(2)); // 91
    }
}
""")
    ],
    2: [
        ("LC0368_LargestDivisibleSubset.java", "LC0368 Largest Divisible Subset", """import java.util.*;

/**
 * Problem: 368. Largest Divisible Subset
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming, Sorting
 *
 * Algorithm:
 * Sort array; LIS-style DP linking divisibility chains nums[i] % nums[j] == 0 and backtracking max end.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0368_LargestDivisibleSubset {
    public List<Integer> largestDivisibleSubset(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length, maxIdx = 0;
        int[] dp = new int[n], prev = new int[n];
        Arrays.fill(dp, 1); Arrays.fill(prev, -1);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (nums[i] % nums[j] == 0 && dp[j] + 1 > dp[i]) {
                    dp[i] = dp[j] + 1; prev[i] = j;
                }
            }
            if (dp[i] > dp[maxIdx]) maxIdx = i;
        }
        LinkedList<Integer> res = new LinkedList<>();
        for (int k = maxIdx; k != -1; k = prev[k]) res.addFirst(nums[k]);
        return res;
    }

    public static void main(String[] args) {
        LC0368_LargestDivisibleSubset sol = new LC0368_LargestDivisibleSubset();
        System.out.println(sol.largestDivisibleSubset(new int[]{1, 2, 4, 8}));
    }
}
"""),
        ("LC0376_WiggleSubsequence.java", "LC0376 Wiggle Subsequence", """/**
 * Problem: 376. Wiggle Subsequence
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Rolling up and down peak-valley DP tracking longest alternating up/down endings.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0376_WiggleSubsequence {
    public int wiggleMaxLength(int[] nums) {
        int up = 1, down = 1;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] > nums[i - 1]) up = down + 1;
            else if (nums[i] < nums[i - 1]) down = up + 1;
        }
        return Math.max(up, down);
    }

    public static void main(String[] args) {
        LC0376_WiggleSubsequence sol = new LC0376_WiggleSubsequence();
        System.out.println(sol.wiggleMaxLength(new int[]{1,7,4,9,2,5})); // 6
    }
}
"""),
        ("LC0377_CombinationSumIV.java", "LC0377 Combination Sum IV", """/**
 * Problem: 377. Combination Sum IV
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Unbounded ordered sum DP iterating outer loop over target 1..target and inner loop over nums.
 *
 * Time Complexity: O(N * T)
 * Space Complexity: O(T)
 */
public class LC0377_CombinationSumIV {
    public int combinationSum4(int[] nums, int target) {
        int[] dp = new int[target + 1];
        dp[0] = 1;
        for (int s = 1; s <= target; s++) {
            for (int n : nums) if (s >= n) dp[s] += dp[s - n];
        }
        return dp[target];
    }

    public static void main(String[] args) {
        LC0377_CombinationSumIV sol = new LC0377_CombinationSumIV();
        System.out.println(sol.combinationSum4(new int[]{1, 2, 3}, 4)); // 7
    }
}
"""),
        ("LC0413_ArithmeticSlices.java", "LC0413 Arithmetic Slices", """/**
 * Problem: 413. Arithmetic Slices
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Track consecutive matching difference count cur; increment total by cur whenever three-term progression holds.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0413_ArithmeticSlices {
    public int numberOfArithmeticSlices(int[] nums) {
        int total = 0, cur = 0;
        for (int i = 2; i < nums.length; i++) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) { cur++; total += cur; }
            else cur = 0;
        }
        return total;
    }

    public static void main(String[] args) {
        LC0413_ArithmeticSlices sol = new LC0413_ArithmeticSlices();
        System.out.println(sol.numberOfArithmeticSlices(new int[]{1, 2, 3, 4})); // 3
    }
}
"""),
        ("LC0474_OnesAndZeroes.java", "LC0474 Ones and Zeroes", """/**
 * Problem: 474. Ones and Zeroes
 * Difficulty: Medium
 * Category: Array, String, Dynamic Programming
 *
 * Algorithm:
 * 2D 0/1 Knapsack optimizing subset count under zero budget m and one budget n backward.
 *
 * Time Complexity: O(L * M * N)
 * Space Complexity: O(M * N)
 */
public class LC0474_OnesAndZeroes {
    public int findMaxForm(String[] strs, int m, int n) {
        int[][] dp = new int[m + 1][n + 1];
        for (String s : strs) {
            int z = 0, o = 0;
            for (char c : s.toCharArray()) { if (c == '0') z++; else o++; }
            for (int i = m; i >= z; i--)
                for (int j = n; j >= o; j--)
                    dp[i][j] = Math.max(dp[i][j], dp[i - z][j - o] + 1);
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        LC0474_OnesAndZeroes sol = new LC0474_OnesAndZeroes();
        System.out.println(sol.findMaxForm(new String[]{"10","0001","111001","1","0"}, 5, 3)); // 4
    }
}
"""),
        ("LC0509_FibonacciNumber.java", "LC0509 Fibonacci Number", """/**
 * Problem: 509. Fibonacci Number
 * Difficulty: Easy
 * Category: Math, Dynamic Programming, Recursion, Memoization
 *
 * Algorithm:
 * Constant-space iterative Fibonacci transition F(n) = F(n - 1) + F(n - 2).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0509_FibonacciNumber {
    public int fib(int n) {
        if (n <= 1) return n;
        int a = 0, b = 1;
        for (int i = 2; i <= n; i++) { int c = a + b; a = b; b = c; }
        return b;
    }

    public static void main(String[] args) {
        LC0509_FibonacciNumber sol = new LC0509_FibonacciNumber();
        System.out.println(sol.fib(10)); // 55
    }
}
""")
    ],
    3: [
        ("LC0516_LongestPalindromicSubsequence.java", "LC0516 Longest Palindromic Subsequence", """/**
 * Problem: 516. Longest Palindromic Subsequence
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Bottom-up interval DP over substring [i..j] maximizing palindrome subsequence length.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0516_LongestPalindromicSubsequence {
    public int longestPalindromeSubseq(String s) {
        int n = s.length();
        int[][] dp = new int[n][n];
        for (int i = n - 1; i >= 0; i--) {
            dp[i][i] = 1;
            for (int j = i + 1; j < n; j++) {
                if (s.charAt(i) == s.charAt(j)) dp[i][j] = dp[i + 1][j - 1] + 2;
                else dp[i][j] = Math.max(dp[i + 1][j], dp[i][j - 1]);
            }
        }
        return dp[0][n - 1];
    }

    public static void main(String[] args) {
        LC0516_LongestPalindromicSubsequence sol = new LC0516_LongestPalindromicSubsequence();
        System.out.println(sol.longestPalindromeSubseq("bbbab")); // 4
    }
}
"""),
        ("LC0583_DeleteOperationTwoStrings.java", "LC0583 Delete Operation for Two Strings", """/**
 * Problem: 583. Delete Operation for Two Strings
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Minimum deletions equals len1 + len2 - 2 * LCS(word1, word2).
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0583_DeleteOperationTwoStrings {
    public int minDistance(String word1, String word2) {
        int m = word1.length(), n = word2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++)
            for (int j = 1; j <= n; j++)
                dp[i][j] = (word1.charAt(i - 1) == word2.charAt(j - 1))
                    ? dp[i - 1][j - 1] + 1
                    : Math.max(dp[i - 1][j], dp[i][j - 1]);
        return m + n - 2 * dp[m][n];
    }

    public static void main(String[] args) {
        LC0583_DeleteOperationTwoStrings sol = new LC0583_DeleteOperationTwoStrings();
        System.out.println(sol.minDistance("sea", "eat")); // 2
    }
}
"""),
        ("LC0646_MaxLengthOfPairChain.java", "LC0646 Maximum Length of Pair Chain", """import java.util.*;

/**
 * Problem: 646. Maximum Length of Pair Chain
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy, Sorting
 *
 * Algorithm:
 * Sort pairs ascending by second element and greedily extend chain whenever start > prevEnd.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0646_MaxLengthOfPairChain {
    public int findLongestChain(int[][] pairs) {
        Arrays.sort(pairs, Comparator.comparingInt(a -> a[1]));
        int curEnd = Integer.MIN_VALUE, count = 0;
        for (int[] p : pairs) {
            if (p[0] > curEnd) { count++; curEnd = p[1]; }
        }
        return count;
    }

    public static void main(String[] args) {
        LC0646_MaxLengthOfPairChain sol = new LC0646_MaxLengthOfPairChain();
        System.out.println(sol.findLongestChain(new int[][]{{1,2},{2,3},{3,4}})); // 2
    }
}
"""),
        ("LC0650_TwoKeysKeyboard.java", "LC0650 2 Keys Keyboard", """/**
 * Problem: 650. 2 Keys Keyboard
 * Difficulty: Medium
 * Category: Math, Dynamic Programming
 *
 * Algorithm:
 * Minimum Copy+Paste operations equal the sum of prime factors of n.
 *
 * Time Complexity: O(sqrt N)
 * Space Complexity: O(1)
 */
public class LC0650_TwoKeysKeyboard {
    public int minSteps(int n) {
        int ops = 0;
        for (int d = 2; n > 1; d++) {
            while (n % d == 0) { ops += d; n /= d; }
        }
        return ops;
    }

    public static void main(String[] args) {
        LC0650_TwoKeysKeyboard sol = new LC0650_TwoKeysKeyboard();
        System.out.println(sol.minSteps(6)); // 5
    }
}
"""),
        ("LC0673_NumberOfLIS.java", "LC0673 Number of Longest Increasing Subsequence", """import java.util.*;

/**
 * Problem: 673. Number of Longest Increasing Subsequence
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Binary Indexed Tree, Segment Tree
 *
 * Algorithm:
 * Maintain parallel arrays len[i] and cnt[i] summing multiplicity of maximal increasing sequences ending at i.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0673_NumberOfLIS {
    public int findNumberOfLIS(int[] nums) {
        int n = nums.length, maxLen = 1;
        int[] len = new int[n], cnt = new int[n];
        Arrays.fill(len, 1); Arrays.fill(cnt, 1);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i]) {
                    if (len[j] + 1 > len[i]) { len[i] = len[j] + 1; cnt[i] = cnt[j]; }
                    else if (len[j] + 1 == len[i]) cnt[i] += cnt[j];
                }
            }
            maxLen = Math.max(maxLen, len[i]);
        }
        int total = 0;
        for (int i = 0; i < n; i++) if (len[i] == maxLen) total += cnt[i];
        return total;
    }

    public static void main(String[] args) {
        LC0673_NumberOfLIS sol = new LC0673_NumberOfLIS();
        System.out.println(sol.findNumberOfLIS(new int[]{1,3,5,4,7})); // 2
    }
}
"""),
        ("LC0712_MinASCIIDeleteSum.java", "LC0712 Minimum ASCII Delete Sum for Two Strings", """/**
 * Problem: 712. Minimum ASCII Delete Sum for Two Strings
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Edit-distance style 2D DP weighting each character deletion by its ASCII value.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0712_MinASCIIDeleteSum {
    public int minimumDeleteSum(String s1, String s2) {
        int m = s1.length(), n = s2.length();
        int[][] dp = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) dp[i][0] = dp[i - 1][0] + s1.charAt(i - 1);
        for (int j = 1; j <= n; j++) dp[0][j] = dp[0][j - 1] + s2.charAt(j - 1);
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                if (s1.charAt(i - 1) == s2.charAt(j - 1)) dp[i][j] = dp[i - 1][j - 1];
                else dp[i][j] = Math.min(dp[i - 1][j] + s1.charAt(i - 1), dp[i][j - 1] + s2.charAt(j - 1));
            }
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        LC0712_MinASCIIDeleteSum sol = new LC0712_MinASCIIDeleteSum();
        System.out.println(sol.minimumDeleteSum("sea", "eat")); // 231
    }
}
""")
    ],
    4: [
        ("LC0714_BestTimeStockWithFee.java", "LC0714 Best Time to Buy and Sell Stock with Transaction Fee", """/**
 * Problem: 714. Best Time to Buy and Sell Stock with Transaction Fee
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Two-state DP (cash, hold) deducting fixed transaction fee on each sale transition.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0714_BestTimeStockWithFee {
    public int maxProfit(int[] prices, int fee) {
        int cash = 0, hold = -prices[0];
        for (int p : prices) {
            cash = Math.max(cash, hold + p - fee);
            hold = Math.max(hold, cash - p);
        }
        return cash;
    }

    public static void main(String[] args) {
        LC0714_BestTimeStockWithFee sol = new LC0714_BestTimeStockWithFee();
        System.out.println(sol.maxProfit(new int[]{1,3,2,8,4,9}, 2)); // 8
    }
}
"""),
        ("LC0740_DeleteAndEarn.java", "LC0740 Delete and Earn", """/**
 * Problem: 740. Delete and Earn
 * Difficulty: Medium
 * Category: Array, Hash Table, Dynamic Programming
 *
 * Algorithm:
 * Bucket total points per distinct value and apply House Robber rolling DP over [0..maxVal].
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(M)
 */
public class LC0740_DeleteAndEarn {
    public int deleteAndEarn(int[] nums) {
        int max = 0;
        for (int n : nums) max = Math.max(max, n);
        int[] pts = new int[max + 1];
        for (int n : nums) pts[n] += n;
        int prev2 = 0, prev1 = 0;
        for (int p : pts) {
            int cur = Math.max(prev1, prev2 + p);
            prev2 = prev1; prev1 = cur;
        }
        return prev1;
    }

    public static void main(String[] args) {
        LC0740_DeleteAndEarn sol = new LC0740_DeleteAndEarn();
        System.out.println(sol.deleteAndEarn(new int[]{3, 4, 2})); // 6
    }
}
"""),
        ("LC0790_DominoAndTrominoTiling.java", "LC0790 Domino and Tromino Tiling", """/**
 * Problem: 790. Domino and Tromino Tiling
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Closed-form linear DP recurrence dp[i] = (2 * dp[i - 1] + dp[i - 3]) % MOD.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0790_DominoAndTrominoTiling {
    public int numTilings(int n) {
        if (n <= 2) return n;
        long mod = 1_000_000_007L;
        long[] dp = new long[n + 1];
        dp[0] = 1; dp[1] = 1; dp[2] = 2;
        for (int i = 3; i <= n; i++) dp[i] = (2 * dp[i - 1] + dp[i - 3]) % mod;
        return (int) dp[n];
    }

    public static void main(String[] args) {
        LC0790_DominoAndTrominoTiling sol = new LC0790_DominoAndTrominoTiling();
        System.out.println(sol.numTilings(3)); // 5
    }
}
"""),
        ("LC0931_MinimumFallingPathSum.java", "LC0931 Minimum Falling Path Sum", """/**
 * Problem: 931. Minimum Falling Path Sum
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Bottom-up row-by-row DP choosing min of three upper-neighbor paths in-place.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC0931_MinimumFallingPathSum {
    public int minFallingPathSum(int[][] matrix) {
        int n = matrix.length;
        for (int r = 1; r < n; r++) {
            for (int c = 0; c < n; c++) {
                int best = matrix[r - 1][c];
                if (c > 0) best = Math.min(best, matrix[r - 1][c - 1]);
                if (c + 1 < n) best = Math.min(best, matrix[r - 1][c + 1]);
                matrix[r][c] += best;
            }
        }
        int ans = Integer.MAX_VALUE;
        for (int v : matrix[n - 1]) ans = Math.min(ans, v);
        return ans;
    }

    public static void main(String[] args) {
        LC0931_MinimumFallingPathSum sol = new LC0931_MinimumFallingPathSum();
        System.out.println(sol.minFallingPathSum(new int[][]{{2,1,3},{6,5,4},{7,8,9}})); // 13
    }
}
"""),
        ("LC0983_MinimumCostForTickets.java", "LC0983 Minimum Cost For Tickets", """/**
 * Problem: 983. Minimum Cost For Tickets
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Calendar DP over days 1..lastDay choosing cheapest 1-day, 7-day, or 30-day pass option on travel days.
 *
 * Time Complexity: O(D)
 * Space Complexity: O(D)
 */
public class LC0983_MinimumCostForTickets {
    public int mincostTickets(int[] days, int[] costs) {
        int last = days[days.length - 1];
        boolean[] travel = new boolean[last + 1];
        for (int d : days) travel[d] = true;
        int[] dp = new int[last + 1];
        for (int d = 1; d <= last; d++) {
            if (!travel[d]) dp[d] = dp[d - 1];
            else {
                int c1 = dp[d - 1] + costs[0];
                int c7 = dp[Math.max(0, d - 7)] + costs[1];
                int c30 = dp[Math.max(0, d - 30)] + costs[2];
                dp[d] = Math.min(c1, Math.min(c7, c30));
            }
        }
        return dp[last];
    }

    public static void main(String[] args) {
        LC0983_MinimumCostForTickets sol = new LC0983_MinimumCostForTickets();
        System.out.println(sol.mincostTickets(new int[]{1,4,6,7,8,20}, new int[]{2,7,15})); // 11
    }
}
"""),
        ("LC1027_LongestArithmeticSubsequence.java", "LC1027 Longest Arithmetic Subsequence", """/**
 * Problem: 1027. Longest Arithmetic Subsequence
 * Difficulty: Medium
 * Category: Array, Hash Table, Binary Search, Dynamic Programming
 *
 * Algorithm:
 * 2D DP table indexed by end position i and shifted step difference (diff + 500) in O(N^2).
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N * R)
 */
public class LC1027_LongestArithmeticSubsequence {
    public int longestArithSeqLength(int[] nums) {
        int n = nums.length, best = 2;
        int[][] dp = new int[n][1001];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                int d = nums[i] - nums[j] + 500;
                dp[i][d] = Math.max(dp[i][d], (dp[j][d] == 0 ? 1 : dp[j][d]) + 1);
                best = Math.max(best, dp[i][d]);
            }
        }
        return best;
    }

    public static void main(String[] args) {
        LC1027_LongestArithmeticSubsequence sol = new LC1027_LongestArithmeticSubsequence();
        System.out.println(sol.longestArithSeqLength(new int[]{9,4,7,2,10})); // 3
    }
}
""")
    ],
    5: [
        ("LC1043_PartitionArrayMaxSum.java", "LC1043 Partition Array for Maximum Sum", """/**
 * Problem: 1043. Partition Array for Maximum Sum
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * 1D DP looking back up to k positions tracking running subarray maximum.
 *
 * Time Complexity: O(N * K)
 * Space Complexity: O(N)
 */
public class LC1043_PartitionArrayMaxSum {
    public int maxSumAfterPartitioning(int[] arr, int k) {
        int n = arr.length;
        int[] dp = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            int max = 0;
            for (int len = 1; len <= k && i - len >= 0; len++) {
                max = Math.max(max, arr[i - len]);
                dp[i] = Math.max(dp[i], dp[i - len] + max * len);
            }
        }
        return dp[n];
    }

    public static void main(String[] args) {
        LC1043_PartitionArrayMaxSum sol = new LC1043_PartitionArrayMaxSum();
        System.out.println(sol.maxSumAfterPartitioning(new int[]{1,15,7,9,2,5,10}, 3)); // 84
    }
}
"""),
        ("LC1048_LongestStringChain.java", "LC1048 Longest String Chain", """import java.util.*;

/**
 * Problem: 1048. Longest String Chain
 * Difficulty: Medium
 * Category: Array, Hash Table, Two Pointers, String, Dynamic Programming
 *
 * Algorithm:
 * Sort words by length ascending and query each single-character deletion predecessor in a DP HashMap.
 *
 * Time Complexity: O(N * L^2)
 * Space Complexity: O(N * L)
 */
public class LC1048_LongestStringChain {
    public int longestStrChain(String[] words) {
        Arrays.sort(words, Comparator.comparingInt(String::length));
        Map<String, Integer> dp = new HashMap<>();
        int best = 1;
        for (String w : words) {
            int len = 1;
            for (int i = 0; i < w.length(); i++) {
                String prev = w.substring(0, i) + w.substring(i + 1);
                len = Math.max(len, dp.getOrDefault(prev, 0) + 1);
            }
            dp.put(w, len);
            best = Math.max(best, len);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1048_LongestStringChain sol = new LC1048_LongestStringChain();
        System.out.println(sol.longestStrChain(new String[]{"a","b","ba","bca","bda","bdca"})); // 4
    }
}
"""),
        ("LC1049_LastStoneWeightII.java", "LC1049 Last Stone Weight II", """/**
 * Problem: 1049. Last Stone Weight II
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Partition stones into two subsets minimizing |S1 - S2| via subset-sum boolean knapsack up to sum / 2.
 *
 * Time Complexity: O(N * Sum)
 * Space Complexity: O(Sum)
 */
public class LC1049_LastStoneWeightII {
    public int lastStoneWeightII(int[] stones) {
        int sum = 0;
        for (int s : stones) sum += s;
        int cap = sum / 2;
        boolean[] dp = new boolean[cap + 1];
        dp[0] = true;
        int maxS1 = 0;
        for (int st : stones) {
            for (int w = cap; w >= st; w--) {
                if (dp[w - st]) { dp[w] = true; maxS1 = Math.max(maxS1, w); }
            }
        }
        return sum - 2 * maxS1;
    }

    public static void main(String[] args) {
        LC1049_LastStoneWeightII sol = new LC1049_LastStoneWeightII();
        System.out.println(sol.lastStoneWeightII(new int[]{2,7,4,1,8,1})); // 1
    }
}
"""),
        ("LC1105_FillingBookcaseShelves.java", "LC1105 Filling Bookcase Shelves", """/**
 * Problem: 1105. Filling Bookcase Shelves
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * 1D DP trying placing suffix of books on the current shelf within shelfWidth while tracking row max height.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1105_FillingBookcaseShelves {
    public int minHeightShelves(int[][] books, int shelfWidth) {
        int n = books.length;
        int[] dp = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            int w = 0, h = 0;
            dp[i] = Integer.MAX_VALUE;
            for (int j = i; j >= 1; j--) {
                w += books[j - 1][0];
                if (w > shelfWidth) break;
                h = Math.max(h, books[j - 1][1]);
                dp[i] = Math.min(dp[i], dp[j - 1] + h);
            }
        }
        return dp[n];
    }

    public static void main(String[] args) {
        LC1105_FillingBookcaseShelves sol = new LC1105_FillingBookcaseShelves();
        System.out.println(sol.minHeightShelves(new int[][]{{1,1},{2,3},{2,3},{1,1}}, 4)); // 4
    }
}
"""),
        ("LC1137_NthTribonacciNumber.java", "LC1137 N-th Tribonacci Number", """/**
 * Problem: 1137. N-th Tribonacci Number
 * Difficulty: Easy
 * Category: Math, Dynamic Programming, Memoization
 *
 * Algorithm:
 * Constant-space iterative rolling sum T(n) = T(n-1) + T(n-2) + T(n-3).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1137_NthTribonacciNumber {
    public int tribonacci(int n) {
        if (n == 0) return 0;
        if (n <= 2) return 1;
        int a = 0, b = 1, c = 1;
        for (int i = 3; i <= n; i++) { int d = a + b + c; a = b; b = c; c = d; }
        return c;
    }

    public static void main(String[] args) {
        LC1137_NthTribonacciNumber sol = new LC1137_NthTribonacciNumber();
        System.out.println(sol.tribonacci(25)); // 1389537
    }
}
"""),
        ("LC1218_LongestSubseqGivenDifference.java", "LC1218 Longest Arithmetic Subsequence of Given Difference", """import java.util.*;

/**
 * Problem: 1218. Longest Arithmetic Subsequence of Given Difference
 * Difficulty: Medium
 * Category: Array, Hash Table, Dynamic Programming
 *
 * Algorithm:
 * HashMap stores longest subsequence ending at value x via dp.getOrDefault(x - difference, 0) + 1.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1218_LongestSubseqGivenDifference {
    public int longestSubsequence(int[] arr, int difference) {
        Map<Integer, Integer> dp = new HashMap<>();
        int best = 0;
        for (int x : arr) {
            int len = dp.getOrDefault(x - difference, 0) + 1;
            dp.put(x, len);
            best = Math.max(best, len);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1218_LongestSubseqGivenDifference sol = new LC1218_LongestSubseqGivenDifference();
        System.out.println(sol.longestSubsequence(new int[]{1,5,7,8,5,3,4,2,1}, -2)); // 4
    }
}
""")
    ],
    6: [
        ("LC1235_MaxProfitInJobScheduling.java", "LC1235 Maximum Profit in Job Scheduling", """import java.util.*;

/**
 * Problem: 1235. Maximum Profit in Job Scheduling
 * Difficulty: Hard
 * Category: Array, Binary Search, Dynamic Programming, Sorting
 *
 * Algorithm:
 * Sort jobs ascending by end time and binary search latest non-overlapping job end for Weighted Interval DP.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC1235_MaxProfitInJobScheduling {
    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int n = startTime.length;
        int[][] jobs = new int[n][3];
        for (int i = 0; i < n; i++) jobs[i] = new int[]{startTime[i], endTime[i], profit[i]};
        Arrays.sort(jobs, Comparator.comparingInt(a -> a[1]));
        TreeMap<Integer, Integer> dp = new TreeMap<>();
        dp.put(0, 0);
        for (int[] job : jobs) {
            int cur = dp.floorEntry(job[0]).getValue() + job[2];
            if (cur > dp.lastEntry().getValue()) dp.put(job[1], cur);
        }
        return dp.lastEntry().getValue();
    }

    public static void main(String[] args) {
        LC1235_MaxProfitInJobScheduling sol = new LC1235_MaxProfitInJobScheduling();
        System.out.println(sol.jobScheduling(new int[]{1,2,3,3}, new int[]{3,4,5,6}, new int[]{50,10,40,70})); // 120
    }
}
"""),
        ("LC1395_CountNumberOfTeams.java", "LC1395 Count Number of Teams", """/**
 * Problem: 1395. Count Number of Teams
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Binary Indexed Tree
 *
 * Algorithm:
 * Pivot on middle soldier j counting smaller/larger elements strictly left and strictly right.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC1395_CountNumberOfTeams {
    public int numTeams(int[] rating) {
        int n = rating.length, teams = 0;
        for (int j = 1; j < n - 1; j++) {
            int leftSmaller = 0, leftLarger = 0, rightSmaller = 0, rightLarger = 0;
            for (int i = 0; i < j; i++) {
                if (rating[i] < rating[j]) leftSmaller++; else leftLarger++;
            }
            for (int k = j + 1; k < n; k++) {
                if (rating[k] < rating[j]) rightSmaller++; else rightLarger++;
            }
            teams += leftSmaller * rightLarger + leftLarger * rightSmaller;
        }
        return teams;
    }

    public static void main(String[] args) {
        LC1395_CountNumberOfTeams sol = new LC1395_CountNumberOfTeams();
        System.out.println(sol.numTeams(new int[]{2, 5, 3, 4, 1})); // 3
    }
}
"""),
        ("LC1626_BestTeamWithNoConflicts.java", "LC1626 Best Team With No Conflicts", """import java.util.*;

/**
 * Problem: 1626. Best Team With No Conflicts
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Sorting
 *
 * Algorithm:
 * Sort players by age ascending then score ascending; compute Maximum Weight Increasing Subsequence by score.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1626_BestTeamWithNoConflicts {
    public int bestTeamScore(int[] scores, int[] ages) {
        int n = scores.length;
        int[][] p = new int[n][2];
        for (int i = 0; i < n; i++) p[i] = new int[]{ages[i], scores[i]};
        Arrays.sort(p, (a, b) -> a[0] != b[0] ? a[0] - b[0] : a[1] - b[1]);
        int[] dp = new int[n];
        int best = 0;
        for (int i = 0; i < n; i++) {
            dp[i] = p[i][1];
            for (int j = 0; j < i; j++) {
                if (p[j][1] <= p[i][1]) dp[i] = Math.max(dp[i], dp[j] + p[i][1]);
            }
            best = Math.max(best, dp[i]);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1626_BestTeamWithNoConflicts sol = new LC1626_BestTeamWithNoConflicts();
        System.out.println(sol.bestTeamScore(new int[]{1,3,5,10,15}, new int[]{1,2,3,4,5})); // 34
    }
}
"""),
        ("LC1911_MaxAlternatingSubseqSum.java", "LC1911 Maximum Alternating Subsequence Sum", """/**
 * Problem: 1911. Maximum Alternating Subsequence Sum
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Two-state DP tracking max alternating sum ending with an even-indexed (+) or odd-indexed (-) pick.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1911_MaxAlternatingSubseqSum {
    public long maxAlternatingSum(int[] nums) {
        long even = 0, odd = 0;
        for (int x : nums) {
            long nEven = Math.max(even, odd + x);
            long nOdd = Math.max(odd, even - x);
            even = nEven; odd = nOdd;
        }
        return even;
    }

    public static void main(String[] args) {
        LC1911_MaxAlternatingSubseqSum sol = new LC1911_MaxAlternatingSubseqSum();
        System.out.println(sol.maxAlternatingSum(new int[]{4, 2, 5, 3})); // 7
    }
}
"""),
        ("LC2140_SolvingQuestionsBrainpower.java", "LC2140 Solving Questions With Brainpower", """/**
 * Problem: 2140. Solving Questions With Brainpower
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Backward DP choosing max(solve i + dp[i + skip + 1], skip i + dp[i + 1]).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC2140_SolvingQuestionsBrainpower {
    public long mostPoints(int[][] questions) {
        int n = questions.length;
        long[] dp = new long[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int next = Math.min(n, i + questions[i][1] + 1);
            dp[i] = Math.max(dp[i + 1], questions[i][0] + dp[next]);
        }
        return dp[0];
    }

    public static void main(String[] args) {
        LC2140_SolvingQuestionsBrainpower sol = new LC2140_SolvingQuestionsBrainpower();
        System.out.println(sol.mostPoints(new int[][]{{3,2},{4,3},{4,4},{2,5}})); // 5
    }
}
"""),
        ("LC2369_ValidPartitionForArray.java", "LC2369 Check if There is a Valid Partition For The Array", """/**
 * Problem: 2369. Check if There is a Valid Partition For The Array
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * 1D DP checking length-2 equal, length-3 equal, and length-3 consecutive ascending partitions.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC2369_ValidPartitionForArray {
    public boolean validPartition(int[] nums) {
        int n = nums.length;
        boolean[] dp = new boolean[n + 1];
        dp[0] = true;
        for (int i = 2; i <= n; i++) {
            if (nums[i - 1] == nums[i - 2] && dp[i - 2]) dp[i] = true;
            else if (i >= 3 && dp[i - 3]) {
                if (nums[i - 1] == nums[i - 2] && nums[i - 2] == nums[i - 3]) dp[i] = true;
                else if (nums[i - 1] == nums[i - 2] + 1 && nums[i - 2] == nums[i - 3] + 1) dp[i] = true;
            }
        }
        return dp[n];
    }

    public static void main(String[] args) {
        LC2369_ValidPartitionForArray sol = new LC2369_ValidPartitionForArray();
        System.out.println(sol.validPartition(new int[]{4,4,4,5,6})); // true
    }
}
""")
    ],
    7: [
        ("LC2466_CountWaysBuildGoodStrings.java", "LC2466 Count Ways To Build Good Strings", """/**
 * Problem: 2466. Count Ways To Build Good Strings
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Count valid lengths i up to high via transitions from i - zero and i - one modulo 10^9 + 7.
 *
 * Time Complexity: O(H)
 * Space Complexity: O(H)
 */
public class LC2466_CountWaysBuildGoodStrings {
    public int countGoodStrings(int low, int high, int zero, int one) {
        long mod = 1_000_000_007L;
        long[] dp = new long[high + 1];
        dp[0] = 1;
        long total = 0;
        for (int i = 1; i <= high; i++) {
            if (i >= zero) dp[i] = (dp[i] + dp[i - zero]) % mod;
            if (i >= one) dp[i] = (dp[i] + dp[i - one]) % mod;
            if (i >= low) total = (total + dp[i]) % mod;
        }
        return (int) total;
    }

    public static void main(String[] args) {
        LC2466_CountWaysBuildGoodStrings sol = new LC2466_CountWaysBuildGoodStrings();
        System.out.println(sol.countGoodStrings(3, 3, 1, 1)); // 8
    }
}
"""),
        ("LC2707_ExtraCharactersInAString.java", "LC2707 Extra Characters in a String", """import java.util.*;

/**
 * Problem: 2707. Extra Characters in a String
 * Difficulty: Medium
 * Category: Array, Hash Table, String, Dynamic Programming, Trie
 *
 * Algorithm:
 * DP minimizing leftover characters over substrings s[j..i) matching a HashSet dictionary.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N + D)
 */
public class LC2707_ExtraCharactersInAString {
    public int minExtraChar(String s, String[] dictionary) {
        Set<String> dict = new HashSet<>(Arrays.asList(dictionary));
        int n = s.length();
        int[] dp = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            dp[i] = dp[i - 1] + 1;
            for (int j = 0; j < i; j++) {
                if (dict.contains(s.substring(j, i))) dp[i] = Math.min(dp[i], dp[j]);
            }
        }
        return dp[n];
    }

    public static void main(String[] args) {
        LC2707_ExtraCharactersInAString sol = new LC2707_ExtraCharactersInAString();
        System.out.println(sol.minExtraChar("leetscode", new String[]{"leet","code","leetcode"})); // 1
    }
}
"""),
        ("LC0403_FrogJump.java", "LC0403 Frog Jump", """import java.util.*;

/**
 * Problem: 403. Frog Jump
 * Difficulty: Hard
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Map each stone coordinate to reachable incoming jump lengths {k-1, k, k+1} dynamically.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0403_FrogJump {
    public boolean canCross(int[] stones) {
        Map<Integer, Set<Integer>> reach = new HashMap<>();
        for (int s : stones) reach.put(s, new HashSet<>());
        reach.get(0).add(0);
        for (int s : stones) {
            for (int k : reach.get(s)) {
                for (int step = k - 1; step <= k + 1; step++) {
                    if (step > 0 && reach.containsKey(s + step)) reach.get(s + step).add(step);
                }
            }
        }
        return !reach.get(stones[stones.length - 1]).isEmpty();
    }

    public static void main(String[] args) {
        LC0403_FrogJump sol = new LC0403_FrogJump();
        System.out.println(sol.canCross(new int[]{0,1,3,5,6,8,12,17})); // true
    }
}
"""),
        ("LC0552_StudentAttendanceRecordII.java", "LC0552 Student Attendance Record II", """/**
 * Problem: 552. Student Attendance Record II
 * Difficulty: Hard
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Finite-state DP counting sequences of length n with 0/1 absences and 0/1/2 trailing lates.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0552_StudentAttendanceRecordII {
    public int checkRecord(int n) {
        long mod = 1_000_000_007L;
        long[][] cur = new long[2][3];
        cur[0][0] = 1;
        for (int day = 0; day < n; day++) {
            long[][] next = new long[2][3];
            for (int a = 0; a < 2; a++) {
                for (int l = 0; l < 3; l++) {
                    long ways = cur[a][l];
                    if (ways == 0) continue;
                    next[a][0] = (next[a][0] + ways) % mod;
                    if (a == 0) next[1][0] = (next[1][0] + ways) % mod;
                    if (l < 2) next[a][l + 1] = (next[a][l + 1] + ways) % mod;
                }
            }
            cur = next;
        }
        long ans = 0;
        for (int a = 0; a < 2; a++) for (int l = 0; l < 3; l++) ans = (ans + cur[a][l]) % mod;
        return (int) ans;
    }

    public static void main(String[] args) {
        LC0552_StudentAttendanceRecordII sol = new LC0552_StudentAttendanceRecordII();
        System.out.println(sol.checkRecord(2)); // 8
    }
}
"""),
        ("LC0629_KInversePairsArray.java", "LC0629 K Inverse Pairs Array", """/**
 * Problem: 629. K Inverse Pairs Array
 * Difficulty: Hard
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Sliding-window prefix optimization over dp[i][j] = sum_{t=0..min(j, i-1)} dp[i-1][j-t].
 *
 * Time Complexity: O(N * K)
 * Space Complexity: O(K)
 */
public class LC0629_KInversePairsArray {
    public int kInversePairs(int n, int k) {
        long mod = 1_000_000_007L;
        long[] dp = new long[k + 1];
        dp[0] = 1;
        for (int i = 1; i <= n; i++) {
            long[] next = new long[k + 1];
            long win = 0;
            for (int j = 0; j <= k; j++) {
                win = (win + dp[j]) % mod;
                if (j >= i) win = (win - dp[j - i] + mod) % mod;
                next[j] = win;
            }
            dp = next;
        }
        return (int) dp[k];
    }

    public static void main(String[] args) {
        LC0629_KInversePairsArray sol = new LC0629_KInversePairsArray();
        System.out.println(sol.kInversePairs(3, 1)); // 2
    }
}
"""),
        ("LC0871_MinNumberRefuelingStops.java", "LC0871 Minimum Number of Refueling Stops", """import java.util.*;

/**
 * Problem: 871. Minimum Number of Refueling Stops
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Greedy, Heap
 *
 * Algorithm:
 * Track fuel reachable stations inside a max-heap and greedily refuel the highest available tank whenever out of fuel.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0871_MinNumberRefuelingStops {
    public int minRefuelStops(int target, int startFuel, int[][] stations) {
        PriorityQueue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());
        int fuel = startFuel, i = 0, stops = 0;
        while (fuel < target) {
            while (i < stations.length && stations[i][0] <= fuel) pq.offer(stations[i++][1]);
            if (pq.isEmpty()) return -1;
            fuel += pq.poll();
            stops++;
        }
        return stops;
    }

    public static void main(String[] args) {
        LC0871_MinNumberRefuelingStops sol = new LC0871_MinNumberRefuelingStops();
        System.out.println(sol.minRefuelStops(100, 10, new int[][]{{10,60},{20,30},{30,30},{60,40}})); // 2
    }
}
""")
    ]
}

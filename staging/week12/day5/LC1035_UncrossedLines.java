/**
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

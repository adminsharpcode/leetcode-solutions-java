/**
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

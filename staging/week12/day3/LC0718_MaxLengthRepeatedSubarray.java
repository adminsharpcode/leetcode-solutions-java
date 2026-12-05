/**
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

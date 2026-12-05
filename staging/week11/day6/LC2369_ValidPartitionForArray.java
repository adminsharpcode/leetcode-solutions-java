/**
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

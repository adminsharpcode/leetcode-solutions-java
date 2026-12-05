/**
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

/**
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

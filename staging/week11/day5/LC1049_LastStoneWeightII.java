/**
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

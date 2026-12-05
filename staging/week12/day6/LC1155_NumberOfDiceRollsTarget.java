/**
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

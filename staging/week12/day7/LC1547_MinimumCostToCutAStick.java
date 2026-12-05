import java.util.*;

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

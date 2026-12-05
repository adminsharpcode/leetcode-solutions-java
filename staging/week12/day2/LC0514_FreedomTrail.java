import java.util.*;

/**
 * Problem: 514. Freedom Trail
 * Difficulty: Hard
 * Category: String, Dynamic Programming, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Bottom-up DP over key index and current ring alignment computing min circular distance across matching letters.
 *
 * Time Complexity: O(K * R^2)
 * Space Complexity: O(K * R)
 */
public class LC0514_FreedomTrail {
    public int findRotateSteps(String ring, String key) {
        int rLen = ring.length(), kLen = key.length();
        int[][] dp = new int[kLen + 1][rLen];
        for (int k = kLen - 1; k >= 0; k--) {
            for (int cur = 0; cur < rLen; cur++) {
                dp[k][cur] = Integer.MAX_VALUE;
                for (int next = 0; next < rLen; next++) {
                    if (ring.charAt(next) == key.charAt(k)) {
                        int diff = Math.abs(cur - next);
                        int step = Math.min(diff, rLen - diff) + 1;
                        dp[k][cur] = Math.min(dp[k][cur], step + dp[k + 1][next]);
                    }
                }
            }
        }
        return dp[0][0];
    }

    public static void main(String[] args) {
        LC0514_FreedomTrail sol = new LC0514_FreedomTrail();
        System.out.println(sol.findRotateSteps("godding", "gd")); // 4
    }
}

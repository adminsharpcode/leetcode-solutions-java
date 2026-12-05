/**
 * Problem: 837. New 21 Game
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Sliding Window, Probability
 *
 * Algorithm:
 * Sliding-window prefix probability over [i - maxPts, i - 1] accumulating draw states < k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0837_New21Game {
    public double new21Game(int n, int k, int maxPts) {
        if (k == 0 || n >= k - 1 + maxPts) return 1.0;
        double[] dp = new double[n + 1];
        dp[0] = 1.0;
        double winSum = 1.0, ans = 0.0;
        for (int i = 1; i <= n; i++) {
            dp[i] = winSum / maxPts;
            if (i < k) winSum += dp[i];
            else ans += dp[i];
            if (i - maxPts >= 0) winSum -= dp[i - maxPts];
        }
        return ans;
    }

    public static void main(String[] args) {
        LC0837_New21Game sol = new LC0837_New21Game();
        System.out.println(sol.new21Game(10, 1, 10)); // 1.0
    }
}

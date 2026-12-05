/**
 * Problem: 2140. Solving Questions With Brainpower
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Backward DP choosing max(solve i + dp[i + skip + 1], skip i + dp[i + 1]).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC2140_SolvingQuestionsBrainpower {
    public long mostPoints(int[][] questions) {
        int n = questions.length;
        long[] dp = new long[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            int next = Math.min(n, i + questions[i][1] + 1);
            dp[i] = Math.max(dp[i + 1], questions[i][0] + dp[next]);
        }
        return dp[0];
    }

    public static void main(String[] args) {
        LC2140_SolvingQuestionsBrainpower sol = new LC2140_SolvingQuestionsBrainpower();
        System.out.println(sol.mostPoints(new int[][]{{3,2},{4,3},{4,4},{2,5}})); // 5
    }
}

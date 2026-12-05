/**
 * Problem: 983. Minimum Cost For Tickets
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Calendar DP over days 1..lastDay choosing cheapest 1-day, 7-day, or 30-day pass option on travel days.
 *
 * Time Complexity: O(D)
 * Space Complexity: O(D)
 */
public class LC0983_MinimumCostForTickets {
    public int mincostTickets(int[] days, int[] costs) {
        int last = days[days.length - 1];
        boolean[] travel = new boolean[last + 1];
        for (int d : days) travel[d] = true;
        int[] dp = new int[last + 1];
        for (int d = 1; d <= last; d++) {
            if (!travel[d]) dp[d] = dp[d - 1];
            else {
                int c1 = dp[d - 1] + costs[0];
                int c7 = dp[Math.max(0, d - 7)] + costs[1];
                int c30 = dp[Math.max(0, d - 30)] + costs[2];
                dp[d] = Math.min(c1, Math.min(c7, c30));
            }
        }
        return dp[last];
    }

    public static void main(String[] args) {
        LC0983_MinimumCostForTickets sol = new LC0983_MinimumCostForTickets();
        System.out.println(sol.mincostTickets(new int[]{1,4,6,7,8,20}, new int[]{2,7,15})); // 11
    }
}

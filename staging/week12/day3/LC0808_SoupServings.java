/**
 * Problem: 808. Soup Servings
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Probability and Statistics
 *
 * Algorithm:
 * Scale servings by 25ml units; return 1.0 early above n >= 4800 and compute memoized 2D probability otherwise.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0808_SoupServings {
    public double soupServings(int n) {
        if (n >= 4800) return 1.0;
        int m = (n + 24) / 25;
        return dfs(m, m, new Double[m + 1][m + 1]);
    }

    private double dfs(int a, int b, Double[][] memo) {
        if (a <= 0 && b <= 0) return 0.5;
        if (a <= 0) return 1.0;
        if (b <= 0) return 0.0;
        if (memo[a][b] != null) return memo[a][b];
        return memo[a][b] = 0.25 * (dfs(a - 4, b, memo) + dfs(a - 3, b - 1, memo) + dfs(a - 2, b - 2, memo) + dfs(a - 1, b - 3, memo));
    }

    public static void main(String[] args) {
        LC0808_SoupServings sol = new LC0808_SoupServings();
        System.out.println(sol.soupServings(50)); // 0.625
    }
}

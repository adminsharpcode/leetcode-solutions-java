/**
 * Problem: 546. Remove Boxes
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Memoization
 *
 * Algorithm:
 * 3D interval memoization dp[l][r][k] where k consecutive boxes equal boxes[l] attach to the left of range [l..r].
 *
 * Time Complexity: O(N^4)
 * Space Complexity: O(N^3)
 */
public class LC0546_RemoveBoxes {
    public int removeBoxes(int[] boxes) {
        int n = boxes.length;
        return dfs(boxes, 0, n - 1, 0, new int[n][n][n]);
    }

    private int dfs(int[] b, int l, int r, int k, int[][][] memo) {
        if (l > r) return 0;
        while (l < r && b[l] == b[l + 1]) { l++; k++; }
        if (memo[l][r][k] != 0) return memo[l][r][k];
        int res = (k + 1) * (k + 1) + dfs(b, l + 1, r, 0, memo);
        for (int m = l + 1; m <= r; m++) {
            if (b[m] == b[l]) res = Math.max(res, dfs(b, l + 1, m - 1, 0, memo) + dfs(b, m, r, k + 1, memo));
        }
        return memo[l][r][k] = res;
    }

    public static void main(String[] args) {
        LC0546_RemoveBoxes sol = new LC0546_RemoveBoxes();
        System.out.println(sol.removeBoxes(new int[]{1,3,2,2,2,3,4,3,1})); // 23
    }
}

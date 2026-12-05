import java.util.*;

/**
 * Problem: 174. Dungeon Game
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Matrix
 *
 * Algorithm:
 * Bottom-right to top-left reverse grid DP computing minimum positive health required at each cell.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0174_DungeonGame {
    public int calculateMinimumHP(int[][] dungeon) {
        int m = dungeon.length, n = dungeon[0].length;
        int[][] dp = new int[m + 1][n + 1];
        for (int[] row : dp) Arrays.fill(row, Integer.MAX_VALUE);
        dp[m][n - 1] = dp[m - 1][n] = 1;
        for (int r = m - 1; r >= 0; r--) {
            for (int c = n - 1; c >= 0; c--) {
                int need = Math.min(dp[r + 1][c], dp[r][c + 1]) - dungeon[r][c];
                dp[r][c] = Math.max(1, need);
            }
        }
        return dp[0][0];
    }

    public static void main(String[] args) {
        LC0174_DungeonGame sol = new LC0174_DungeonGame();
        System.out.println(sol.calculateMinimumHP(new int[][]{{-2,-3,3},{-5,-10,1},{10,30,-5}})); // 7
    }
}

/**
 * Problem: 980. Unique Paths III
 * Difficulty: Hard
 * Category: Array, Backtracking, Bit Manipulation, Matrix
 *
 * Algorithm:
 * Backtracking Hamiltonian walk from start square 1 counting paths reaching end 2 having visited all empty squares.
 *
 * Time Complexity: O(3^(M*N))
 * Space Complexity: O(M * N)
 */
public class LC0980_UniquePathsIII {
    public int uniquePathsIII(int[][] grid) {
        int sr = 0, sc = 0, walkables = 1;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 1) { sr = r; sc = c; }
                else if (grid[r][c] == 0) walkables++;
            }
        }
        return dfs(grid, sr, sc, walkables);
    }

    private int dfs(int[][] g, int r, int c, int rem) {
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] == -1) return 0;
        if (g[r][c] == 2) return rem == 0 ? 1 : 0;
        int orig = g[r][c];
        g[r][c] = -1;
        int total = dfs(g, r + 1, c, rem - 1) + dfs(g, r - 1, c, rem - 1) + dfs(g, r, c + 1, rem - 1) + dfs(g, r, c - 1, rem - 1);
        g[r][c] = orig;
        return total;
    }

    public static void main(String[] args) {
        LC0980_UniquePathsIII sol = new LC0980_UniquePathsIII();
        System.out.println(sol.uniquePathsIII(new int[][]{{1,0,0,0},{0,0,0,0},{0,0,2,-1}})); // 2
    }
}

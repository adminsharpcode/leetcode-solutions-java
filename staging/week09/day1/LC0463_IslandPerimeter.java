/**
 * Problem: 463. Island Perimeter
 * Difficulty: Easy
 * Category: Array, Depth-First Search, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Add 4 per land cell and subtract 2 for each shared top or left adjacent land neighbor.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(1)
 */
public class LC0463_IslandPerimeter {
    public int islandPerimeter(int[][] grid) {
        int p = 0;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 1) {
                    p += 4;
                    if (r > 0 && grid[r - 1][c] == 1) p -= 2;
                    if (c > 0 && grid[r][c - 1] == 1) p -= 2;
                }
            }
        }
        return p;
    }

    public static void main(String[] args) {
        LC0463_IslandPerimeter sol = new LC0463_IslandPerimeter();
        System.out.println(sol.islandPerimeter(new int[][]{{0,1,0,0},{1,1,1,0},{0,1,0,0},{1,1,0,0}})); // 16
    }
}

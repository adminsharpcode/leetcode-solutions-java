import java.util.*;

/**
 * Problem: 733. Flood Fill
 * Difficulty: Easy
 * Category: Array, Depth-First Search, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Connected 4-directional DFS painting matching original source color with target color when color != target.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC0733_FloodFill {
    public int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int orig = image[sr][sc];
        if (orig != color) dfs(image, sr, sc, orig, color);
        return image;
    }

    private void dfs(int[][] img, int r, int c, int orig, int color) {
        if (r < 0 || r >= img.length || c < 0 || c >= img[0].length || img[r][c] != orig) return;
        img[r][c] = color;
        dfs(img, r + 1, c, orig, color); dfs(img, r - 1, c, orig, color);
        dfs(img, r, c + 1, orig, color); dfs(img, r, c - 1, orig, color);
    }

    public static void main(String[] args) {
        LC0733_FloodFill sol = new LC0733_FloodFill();
        System.out.println(Arrays.deepToString(sol.floodFill(new int[][]{{1,1,1},{1,1,0},{1,0,1}}, 1, 1, 2)));
    }
}

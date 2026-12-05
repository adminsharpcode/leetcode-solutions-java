import java.util.*;

/**
 * Problem: 289. Game of Life
 * Difficulty: Medium
 * Category: Array, Matrix, Simulation
 *
 * Algorithm:
 * Encode next state in bit 1 while preserving original state in bit 0, then right-shift every cell by 1.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(1)
 */
public class LC0289_GameOfLife {
    public void gameOfLife(int[][] board) {
        int m = board.length, n = board[0].length;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int live = countNeighbors(board, r, c, m, n);
                if ((board[r][c] & 1) == 1 && (live == 2 || live == 3)) board[r][c] |= 2;
                else if ((board[r][c] & 1) == 0 && live == 3) board[r][c] |= 2;
            }
        }
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) board[r][c] >>= 1;
    }

    private int countNeighbors(int[][] b, int r, int c, int m, int n) {
        int cnt = 0;
        for (int dr = -1; dr <= 1; dr++) {
            for (int dc = -1; dc <= 1; dc++) {
                if (dr == 0 && dc == 0) continue;
                int nr = r + dr, nc = c + dc;
                if (nr >= 0 && nr < m && nc >= 0 && nc < n) cnt += b[nr][nc] & 1;
            }
        }
        return cnt;
    }

    public static void main(String[] args) {
        LC0289_GameOfLife sol = new LC0289_GameOfLife();
        int[][] b = {{0,1,0},{0,0,1},{1,1,1},{0,0,0}};
        sol.gameOfLife(b);
        System.out.println(Arrays.deepToString(b));
    }
}

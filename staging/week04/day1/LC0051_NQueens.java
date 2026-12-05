import java.util.*;

/**
 * Problem: 51. N-Queens
 * Difficulty: Hard
 * Category: Array, Backtracking
 *
 * Algorithm:
 * Place one queen per row while tracking attacked columns, main diagonals, and anti-diagonals in O(1).
 * Construct string boards upon reaching row n.
 *
 * Time Complexity: O(N!)
 * Space Complexity: O(N^2)
 */
public class LC0051_NQueens {

    public List<List<String>> solveNQueens(int n) {
        List<List<String>> res = new ArrayList<>();
        char[][] board = new char[n][n];
        for (char[] row : board) Arrays.fill(row, '.');

        boolean[] cols = new boolean[n];
        boolean[] diag1 = new boolean[2 * n];
        boolean[] diag2 = new boolean[2 * n];

        backtrack(0, n, board, cols, diag1, diag2, res);
        return res;
    }

    private void backtrack(int r, int n, char[][] board, boolean[] cols, boolean[] diag1, boolean[] diag2, List<List<String>> res) {
        if (r == n) {
            List<String> snapshot = new ArrayList<>();
            for (char[] row : board) snapshot.add(new String(row));
            res.add(snapshot);
            return;
        }
        for (int c = 0; c < n; c++) {
            int d1 = r - c + n, d2 = r + c;
            if (cols[c] || diag1[d1] || diag2[d2]) continue;
            cols[c] = diag1[d1] = diag2[d2] = true;
            board[r][c] = 'Q';
            backtrack(r + 1, n, board, cols, diag1, diag2, res);
            board[r][c] = '.';
            cols[c] = diag1[d1] = diag2[d2] = false;
        }
    }

    public static void main(String[] args) {
        LC0051_NQueens sol = new LC0051_NQueens();
        System.out.println("4-Queens solutions: " + sol.solveNQueens(4).size()); // 2
    }
}

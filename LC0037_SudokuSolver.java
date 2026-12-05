import java.util.*;

/**
 * Problem: 37. Sudoku Solver
 * Difficulty: Hard
 * Category: Array, Hash Table, Backtracking, Matrix
 *
 * Algorithm:
 * Recursive backtracking across empty '.' cells with row, column, and 3x3 box validity checks.
 * Place digits '1'..'9' incrementally and backtrack on constraint conflicts.
 *
 * Time Complexity: O(9^M)
 * Space Complexity: O(M)
 */
public class LC0037_SudokuSolver {

    public void solveSudoku(char[][] board) {
        solve(board);
    }

    private boolean solve(char[][] board) {
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                if (board[r][c] == '.') {
                    for (char d = '1'; d <= '9'; d++) {
                        if (isValid(board, r, c, d)) {
                            board[r][c] = d;
                            if (solve(board)) return true;
                            board[r][c] = '.';
                        }
                    }
                    return false;
                }
            }
        }
        return true;
    }

    private boolean isValid(char[][] board, int r, int c, char d) {
        int boxRow = 3 * (r / 3), boxCol = 3 * (c / 3);
        for (int i = 0; i < 9; i++) {
            if (board[r][i] == d || board[i][c] == d) return false;
            if (board[boxRow + i / 3][boxCol + i % 3] == d) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0037_SudokuSolver sol = new LC0037_SudokuSolver();
        char[][] board = {
            {'5','3','.','.','7','.','.','.','.'},
            {'6','.','.','1','9','5','.','.','.'},
            {'.','9','8','.','.','.','.','6','.'},
            {'8','.','.','.','6','.','.','.','3'},
            {'4','.','.','8','.','3','.','.','1'},
            {'7','.','.','.','2','.','.','.','6'},
            {'.','6','.','.','.','.','2','8','.'},
            {'.','.','.','4','1','9','.','.','5'},
            {'.','.','.','.','8','.','.','7','9'}
        };
        sol.solveSudoku(board);
        System.out.println("Top-left solved row: " + Arrays.toString(board[0]));
    }
}

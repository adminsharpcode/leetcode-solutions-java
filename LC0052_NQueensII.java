/**
 * Problem: 52. N-Queens II
 * Difficulty: Hard
 * Category: Backtracking
 *
 * Algorithm:
 * Bitmask or boolean-array backtracking row by row to count valid N-Queens configurations without allocating boards.
 *
 * Time Complexity: O(N!)
 * Space Complexity: O(N)
 */
public class LC0052_NQueensII {

    private int count = 0;

    public int totalNQueens(int n) {
        count = 0;
        dfs(0, n, new boolean[n], new boolean[2 * n], new boolean[2 * n]);
        return count;
    }

    private void dfs(int r, int n, boolean[] cols, boolean[] d1, boolean[] d2) {
        if (r == n) {
            count++;
            return;
        }
        for (int c = 0; c < n; c++) {
            int idx1 = r - c + n, idx2 = r + c;
            if (cols[c] || d1[idx1] || d2[idx2]) continue;
            cols[c] = d1[idx1] = d2[idx2] = true;
            dfs(r + 1, n, cols, d1, d2);
            cols[c] = d1[idx1] = d2[idx2] = false;
        }
    }

    public static void main(String[] args) {
        LC0052_NQueensII sol = new LC0052_NQueensII();
        System.out.println("Total 4-Queens: " + sol.totalNQueens(4)); // 2
        System.out.println("Total 8-Queens: " + sol.totalNQueens(8)); // 92
    }
}

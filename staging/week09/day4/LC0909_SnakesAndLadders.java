import java.util.*;

/**
 * Problem: 909. Snakes and Ladders
 * Difficulty: Medium
 * Category: Array, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Map boustrophedon board numbers 1..N^2 to (r, c) coordinates and run unweighted shortest-path BFS for 1..6 rolls.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0909_SnakesAndLadders {
    public int snakesAndLadders(int[][] board) {
        int n = board.length, goal = n * n;
        boolean[] vis = new boolean[goal + 1];
        Queue<Integer> q = new LinkedList<>();
        q.offer(1); vis[1] = true;
        int rolls = 0;
        while (!q.isEmpty()) {
            rolls++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int cur = q.poll();
                for (int step = 1; step <= 6 && cur + step <= goal; step++) {
                    int next = cur + step;
                    int[] rc = toCoords(next, n);
                    int dest = board[rc[0]][rc[1]] != -1 ? board[rc[0]][rc[1]] : next;
                    if (dest == goal) return rolls;
                    if (!vis[dest]) { vis[dest] = true; q.offer(dest); }
                }
            }
        }
        return -1;
    }

    private int[] toCoords(int sq, int n) {
        int rowFromBottom = (sq - 1) / n;
        int r = n - 1 - rowFromBottom;
        int c = (rowFromBottom % 2 == 0) ? (sq - 1) % n : n - 1 - (sq - 1) % n;
        return new int[]{r, c};
    }

    public static void main(String[] args) {
        LC0909_SnakesAndLadders sol = new LC0909_SnakesAndLadders();
        System.out.println(sol.snakesAndLadders(new int[][]{{-1,-1},{-1,3}})); // 1
    }
}

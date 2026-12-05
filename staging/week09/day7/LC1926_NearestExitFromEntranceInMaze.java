import java.util.*;

/**
 * Problem: 1926. Nearest Exit from Entrance in Maze
 * Difficulty: Medium
 * Category: Array, Breadth-First Search, Matrix
 *
 * Algorithm:
 * Level-by-level BFS from entrance returning steps when reaching any non-entrance border empty cell.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1926_NearestExitFromEntranceInMaze {
    public int nearestExit(char[][] maze, int[] entrance) {
        int m = maze.length, n = maze[0].length;
        Queue<int[]> q = new LinkedList<>();
        q.offer(entrance);
        maze[entrance[0]][entrance[1]] = '+';
        int steps = 0;
        int[][] dirs = {{1,0},{-1,0},{0,1},{0,-1}};
        while (!q.isEmpty()) {
            steps++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.poll();
                for (int[] d : dirs) {
                    int nr = cur[0] + d[0], nc = cur[1] + d[1];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && maze[nr][nc] == '.') {
                        if (nr == 0 || nr == m - 1 || nc == 0 || nc == n - 1) return steps;
                        maze[nr][nc] = '+';
                        q.offer(new int[]{nr, nc});
                    }
                }
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        LC1926_NearestExitFromEntranceInMaze sol = new LC1926_NearestExitFromEntranceInMaze();
        System.out.println(sol.nearestExit(new char[][]{{'+','+','.'},{'.','.','.'},{'+','+','+'}}, new int[]{1,2})); // 2
    }
}

import java.util.*;

/**
 * Problem: 1306. Jump Game III
 * Difficulty: Medium
 * Category: Array, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * BFS jumping from index i to i + arr[i] and i - arr[i] while negating visited values to avoid cycles.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1306_JumpGameIII {
    public boolean canReach(int[] arr, int start) {
        Queue<Integer> q = new LinkedList<>();
        q.offer(start);
        while (!q.isEmpty()) {
            int i = q.poll();
            if (arr[i] == 0) return true;
            if (arr[i] < 0) continue;
            int step = arr[i]; arr[i] = -step;
            if (i + step < arr.length) q.offer(i + step);
            if (i - step >= 0) q.offer(i - step);
        }
        return false;
    }

    public static void main(String[] args) {
        LC1306_JumpGameIII sol = new LC1306_JumpGameIII();
        System.out.println(sol.canReach(new int[]{4,2,3,0,3,1,2}, 5)); // true
    }
}

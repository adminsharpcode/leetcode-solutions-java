import java.util.*;

/**
 * Problem: 502. IPO
 * Difficulty: Hard
 * Category: Array, Greedy, Sorting, Heap
 *
 * Algorithm:
 * Sort projects ascending by required capital.
 * Push all projects affordable under current capital w into a max-heap of profits; greedily pick top profit k times.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0502_IPO {

    public int findMaximizedCapital(int k, int w, int[] profits, int[] capital) {
        int n = profits.length;
        int[][] projects = new int[n][2];
        for (int i = 0; i < n; i++) projects[i] = new int[]{capital[i], profits[i]};
        Arrays.sort(projects, Comparator.comparingInt(a -> a[0]));

        PriorityQueue<Integer> maxProfit = new PriorityQueue<>(Collections.reverseOrder());
        int idx = 0;
        for (int i = 0; i < k; i++) {
            while (idx < n && projects[idx][0] <= w) {
                maxProfit.offer(projects[idx++][1]);
            }
            if (maxProfit.isEmpty()) break;
            w += maxProfit.poll();
        }
        return w;
    }

    public static void main(String[] args) {
        LC0502_IPO sol = new LC0502_IPO();
        System.out.println(sol.findMaximizedCapital(2, 0, new int[]{1,2,3}, new int[]{0,1,1})); // 4
    }
}

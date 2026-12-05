import java.util.*;

/**
 * Problem: 1029. Two City Scheduling
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort people by relative opportunity cost (costA - costB) ascending; send first half to A and rest to B.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1029_TwoCityScheduling {
    public int twoCitySchedCost(int[][] costs) {
        Arrays.sort(costs, Comparator.comparingInt(a -> a[0] - a[1]));
        int total = 0, half = costs.length / 2;
        for (int i = 0; i < half; i++) total += costs[i][0] + costs[i + half][1];
        return total;
    }

    public static void main(String[] args) {
        LC1029_TwoCityScheduling sol = new LC1029_TwoCityScheduling();
        System.out.println(sol.twoCitySchedCost(new int[][]{{10,20},{30,200},{400,50},{30,20}})); // 110
    }
}

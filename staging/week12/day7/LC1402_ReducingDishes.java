import java.util.*;

/**
 * Problem: 1402. Reducing Dishes
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Greedy, Sorting
 *
 * Algorithm:
 * Sort satisfaction descending and greedily add suffix dishes while running prefix sum remains positive.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1402_ReducingDishes {
    public int maxSatisfaction(int[] satisfaction) {
        Arrays.sort(satisfaction);
        int pref = 0, total = 0;
        for (int i = satisfaction.length - 1; i >= 0 && pref + satisfaction[i] > 0; i--) {
            pref += satisfaction[i];
            total += pref;
        }
        return total;
    }

    public static void main(String[] args) {
        LC1402_ReducingDishes sol = new LC1402_ReducingDishes();
        System.out.println(sol.maxSatisfaction(new int[]{-1,-8,0,5,-9})); // 14
    }
}

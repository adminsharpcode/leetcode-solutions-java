import java.util.*;

/**
 * Problem: 945. Minimum Increment to Make Array Unique
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting, Counting
 *
 * Algorithm:
 * Sort array and enforce nums[i] >= prev + 1 greedily, accumulating required increments.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0945_MinIncrementMakeArrayUnique {
    public int minIncrementForUnique(int[] nums) {
        Arrays.sort(nums);
        int moves = 0, need = 0;
        for (int n : nums) {
            if (n < need) moves += need - n;
            need = Math.max(need, n) + 1;
        }
        return moves;
    }

    public static void main(String[] args) {
        LC0945_MinIncrementMakeArrayUnique sol = new LC0945_MinIncrementMakeArrayUnique();
        System.out.println(sol.minIncrementForUnique(new int[]{3,2,1,2,1,7})); // 6
    }
}

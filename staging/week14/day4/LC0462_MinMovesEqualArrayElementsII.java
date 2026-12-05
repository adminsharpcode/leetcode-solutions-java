import java.util.*;

/**
 * Problem: 462. Minimum Moves to Equal Array Elements II
 * Difficulty: Medium
 * Category: Array, Math, Sorting
 *
 * Algorithm:
 * Median minimizes L1 deviation; sum paired differences nums[r] - nums[l] after sorting.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0462_MinMovesEqualArrayElementsII {
    public int minMoves2(int[] nums) {
        Arrays.sort(nums);
        int l = 0, r = nums.length - 1, moves = 0;
        while (l < r) moves += nums[r--] - nums[l++];
        return moves;
    }

    public static void main(String[] args) {
        LC0462_MinMovesEqualArrayElementsII sol = new LC0462_MinMovesEqualArrayElementsII();
        System.out.println(sol.minMoves2(new int[]{1, 10, 2, 9})); // 16
    }
}

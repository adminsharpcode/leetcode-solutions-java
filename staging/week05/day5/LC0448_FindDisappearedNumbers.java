import java.util.*;

/**
 * Problem: 448. Find All Numbers Disappeared in an Array
 * Difficulty: Easy
 * Category: Array, Hash Table
 *
 * Algorithm:
 * Mark visited indices negative using values in 1..n; remaining positive indices identify missing numbers.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0448_FindDisappearedNumbers {
    public List<Integer> findDisappearedNumbers(int[] nums) {
        for (int n : nums) {
            int idx = Math.abs(n) - 1;
            if (nums[idx] > 0) nums[idx] = -nums[idx];
        }
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] > 0) res.add(i + 1);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0448_FindDisappearedNumbers sol = new LC0448_FindDisappearedNumbers();
        System.out.println(sol.findDisappearedNumbers(new int[]{4,3,2,7,8,2,3,1})); // [5, 6]
    }
}

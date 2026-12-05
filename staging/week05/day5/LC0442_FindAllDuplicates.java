import java.util.*;

/**
 * Problem: 442. Find All Duplicates in an Array
 * Difficulty: Medium
 * Category: Array, Hash Table
 *
 * Algorithm:
 * In-place sign negation marking: seeing a negative entry at index abs(x)-1 indicates duplicate x.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0442_FindAllDuplicates {
    public List<Integer> findDuplicates(int[] nums) {
        List<Integer> res = new ArrayList<>();
        for (int n : nums) {
            int idx = Math.abs(n) - 1;
            if (nums[idx] < 0) res.add(idx + 1);
            nums[idx] = -nums[idx];
        }
        return res;
    }

    public static void main(String[] args) {
        LC0442_FindAllDuplicates sol = new LC0442_FindAllDuplicates();
        System.out.println(sol.findDuplicates(new int[]{4,3,2,7,8,2,3,1})); // [2, 3]
    }
}

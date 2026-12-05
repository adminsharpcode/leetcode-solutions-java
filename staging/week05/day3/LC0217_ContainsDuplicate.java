import java.util.*;

/**
 * Problem: 217. Contains Duplicate
 * Difficulty: Easy
 * Category: Array, Hash Table, Sorting
 *
 * Algorithm:
 * Insert elements into a HashSet; return true immediately if add() returns false.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0217_ContainsDuplicate {
    public boolean containsDuplicate(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        for (int n : nums) {
            if (!seen.add(n)) return true;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0217_ContainsDuplicate sol = new LC0217_ContainsDuplicate();
        System.out.println(sol.containsDuplicate(new int[]{1, 2, 3, 1})); // true
    }
}

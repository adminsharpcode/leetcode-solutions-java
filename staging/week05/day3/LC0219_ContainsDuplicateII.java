import java.util.*;

/**
 * Problem: 219. Contains Duplicate II
 * Difficulty: Easy
 * Category: Array, Hash Table, Sliding Window
 *
 * Algorithm:
 * Maintain sliding HashSet of at most k recent numbers; duplicate insertion within window confirms distance <= k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(K)
 */
public class LC0219_ContainsDuplicateII {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        Set<Integer> win = new HashSet<>();
        for (int i = 0; i < nums.length; i++) {
            if (i > k) win.remove(nums[i - k - 1]);
            if (!win.add(nums[i])) return true;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0219_ContainsDuplicateII sol = new LC0219_ContainsDuplicateII();
        System.out.println(sol.containsNearbyDuplicate(new int[]{1, 2, 3, 1}, 3)); // true
    }
}

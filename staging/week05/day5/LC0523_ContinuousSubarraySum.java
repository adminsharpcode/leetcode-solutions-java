import java.util.*;

/**
 * Problem: 523. Continuous Subarray Sum
 * Difficulty: Medium
 * Category: Array, Hash Table, Math, Prefix Sum
 *
 * Algorithm:
 * Store earliest index seen for each prefix sum modulo k; matching remainders separated by >= 2 sum to a multiple of k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(K)
 */
public class LC0523_ContinuousSubarraySum {
    public boolean checkSubarraySum(int[] nums, int k) {
        Map<Integer, Integer> seen = new HashMap<>();
        seen.put(0, -1);
        int rem = 0;
        for (int i = 0; i < nums.length; i++) {
            rem = (rem + nums[i]) % k;
            if (seen.containsKey(rem)) {
                if (i - seen.get(rem) >= 2) return true;
            } else {
                seen.put(rem, i);
            }
        }
        return false;
    }

    public static void main(String[] args) {
        LC0523_ContinuousSubarraySum sol = new LC0523_ContinuousSubarraySum();
        System.out.println(sol.checkSubarraySum(new int[]{23, 2, 4, 6, 7}, 6)); // true
    }
}

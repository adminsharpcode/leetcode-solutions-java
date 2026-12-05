import java.util.*;

/**
 * Problem: 560. Subarray Sum Equals K
 * Difficulty: Medium
 * Category: Array, Hash Table, Prefix Sum
 *
 * Algorithm:
 * Maintain HashMap from prefix sum -> frequency.
 * At each step, add counts of (prefixSum - k) already observed.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0560_SubarraySumEqualsK {

    public int subarraySum(int[] nums, int k) {
        Map<Integer, Integer> counts = new HashMap<>();
        counts.put(0, 1);
        int sum = 0, res = 0;

        for (int n : nums) {
            sum += n;
            res += counts.getOrDefault(sum - k, 0);
            counts.merge(sum, 1, Integer::sum);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0560_SubarraySumEqualsK sol = new LC0560_SubarraySumEqualsK();
        System.out.println(sol.subarraySum(new int[]{1, 1, 1}, 2)); // 2
    }
}

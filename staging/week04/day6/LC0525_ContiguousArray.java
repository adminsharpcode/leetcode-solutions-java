import java.util.*;

/**
 * Problem: 525. Contiguous Array
 * Difficulty: Medium
 * Category: Array, Hash Table, Prefix Sum
 *
 * Algorithm:
 * Map 0 -> -1 and 1 -> +1; track earliest index seen for each running prefix sum in a HashMap.
 * Matching prefix sums span equal counts of 0s and 1s.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0525_ContiguousArray {

    public int findMaxLength(int[] nums) {
        Map<Integer, Integer> firstSeen = new HashMap<>();
        firstSeen.put(0, -1);
        int sum = 0, maxLen = 0;

        for (int i = 0; i < nums.length; i++) {
            sum += (nums[i] == 1 ? 1 : -1);
            if (firstSeen.containsKey(sum)) {
                maxLen = Math.max(maxLen, i - firstSeen.get(sum));
            } else {
                firstSeen.put(sum, i);
            }
        }
        return maxLen;
    }

    public static void main(String[] args) {
        LC0525_ContiguousArray sol = new LC0525_ContiguousArray();
        System.out.println(sol.findMaxLength(new int[]{0, 1, 0})); // 2
    }
}

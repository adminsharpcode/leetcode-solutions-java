import java.util.*;

/**
 * Problem: 532. K-diff Pairs in an Array
 * Difficulty: Medium
 * Category: Array, Hash Table, Two Pointers, Sorting
 *
 * Algorithm:
 * Frequency map checks if n + k exists (or frequency >= 2 when k == 0).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0532_KDiffPairsInArray {
    public int findPairs(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int n : nums) freq.merge(n, 1, Integer::sum);
        int count = 0;
        for (int key : freq.keySet()) {
            if (k == 0) {
                if (freq.get(key) >= 2) count++;
            } else if (freq.containsKey(key + k)) {
                count++;
            }
        }
        return count;
    }

    public static void main(String[] args) {
        LC0532_KDiffPairsInArray sol = new LC0532_KDiffPairsInArray();
        System.out.println(sol.findPairs(new int[]{3, 1, 4, 1, 5}, 2)); // 2
    }
}

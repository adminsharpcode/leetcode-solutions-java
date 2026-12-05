import java.util.*;

/**
 * Problem: 350. Intersection of Two Arrays II
 * Difficulty: Easy
 * Category: Array, Hash Table, Two Pointers, Sorting
 *
 * Algorithm:
 * Frequency HashMap counts occurrences in nums1 and matches decrements from nums2.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N)
 */
public class LC0350_IntersectionOfTwoArraysII {
    public int[] intersect(int[] nums1, int[] nums2) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int n : nums1) freq.merge(n, 1, Integer::sum);
        List<Integer> list = new ArrayList<>();
        for (int n : nums2) {
            if (freq.getOrDefault(n, 0) > 0) {
                list.add(n);
                freq.put(n, freq.get(n) - 1);
            }
        }
        return list.stream().mapToInt(Integer::intValue).toArray();
    }

    public static void main(String[] args) {
        LC0350_IntersectionOfTwoArraysII sol = new LC0350_IntersectionOfTwoArraysII();
        System.out.println(Arrays.toString(sol.intersect(new int[]{4,9,5}, new int[]{9,4,9,8,4})));
    }
}

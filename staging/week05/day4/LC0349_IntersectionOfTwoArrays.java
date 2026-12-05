import java.util.*;

/**
 * Problem: 349. Intersection of Two Arrays
 * Difficulty: Easy
 * Category: Array, Hash Table, Two Pointers, Binary Search
 *
 * Algorithm:
 * HashSet deduplication filtering common elements across both input arrays.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N)
 */
public class LC0349_IntersectionOfTwoArrays {
    public int[] intersection(int[] nums1, int[] nums2) {
        Set<Integer> s1 = new HashSet<>();
        for (int n : nums1) s1.add(n);
        Set<Integer> res = new HashSet<>();
        for (int n : nums2) if (s1.contains(n)) res.add(n);
        int[] out = new int[res.size()];
        int i = 0;
        for (int n : res) out[i++] = n;
        return out;
    }

    public static void main(String[] args) {
        LC0349_IntersectionOfTwoArrays sol = new LC0349_IntersectionOfTwoArrays();
        System.out.println(Arrays.toString(sol.intersection(new int[]{1,2,2,1}, new int[]{2,2}))); // [2]
    }
}

import java.util.*;

/**
 * Problem: 454. 4Sum II
 * Difficulty: Medium
 * Category: Array, Hash Table
 *
 * Algorithm:
 * Meet-in-the-middle HashMap counting pairwise sums A[i] + B[j], then querying negated C[k] + D[l].
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0454_FourSumII {
    public int fourSumCount(int[] nums1, int[] nums2, int[] nums3, int[] nums4) {
        Map<Integer, Integer> sums = new HashMap<>();
        for (int a : nums1) for (int b : nums2) sums.merge(a + b, 1, Integer::sum);
        int count = 0;
        for (int c : nums3) for (int d : nums4) count += sums.getOrDefault(-(c + d), 0);
        return count;
    }

    public static void main(String[] args) {
        LC0454_FourSumII sol = new LC0454_FourSumII();
        System.out.println(sol.fourSumCount(new int[]{1,2}, new int[]{-2,-1}, new int[]{-1,2}, new int[]{0,2})); // 2
    }
}

import java.util.*;

/**
 * Problem: 164. Maximum Gap
 * Difficulty: Medium
 * Category: Array, Sorting, Bucket Sort, Radix Sort
 *
 * Algorithm:
 * Pigeonhole bucket sort distributes elements into buckets of width max(1, (max - min) / (n - 1)); compare adjacent bucket extremes.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0164_MaximumGap {
    public int maximumGap(int[] nums) {
        int n = nums.length;
        if (n < 2) return 0;
        int min = Integer.MAX_VALUE, max = Integer.MIN_VALUE;
        for (int x : nums) { min = Math.min(min, x); max = Math.max(max, x); }
        if (min == max) return 0;

        int gap = Math.max(1, (max - min) / (n - 1));
        int count = (max - min) / gap + 1;
        int[] bMin = new int[count], bMax = new int[count];
        Arrays.fill(bMin, Integer.MAX_VALUE);
        Arrays.fill(bMax, Integer.MIN_VALUE);

        for (int x : nums) {
            int b = (x - min) / gap;
            bMin[b] = Math.min(bMin[b], x);
            bMax[b] = Math.max(bMax[b], x);
        }
        int best = 0, prevMax = min;
        for (int i = 0; i < count; i++) {
            if (bMin[i] == Integer.MAX_VALUE) continue;
            best = Math.max(best, bMin[i] - prevMax);
            prevMax = bMax[i];
        }
        return best;
    }

    public static void main(String[] args) {
        LC0164_MaximumGap sol = new LC0164_MaximumGap();
        System.out.println(sol.maximumGap(new int[]{3, 6, 9, 1})); // 3
    }
}

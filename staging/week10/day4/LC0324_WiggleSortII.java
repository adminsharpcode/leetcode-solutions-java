import java.util.*;

/**
 * Problem: 324. Wiggle Sort II
 * Difficulty: Medium
 * Category: Array, Divide and Conquer, Sorting
 *
 * Algorithm:
 * Sort copy descending and weave larger half into odd slots and smaller half into even slots from top down.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0324_WiggleSortII {
    public void wiggleSort(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int n = nums.length, mid = (n - 1) / 2, end = n - 1;
        for (int i = 0; i < n; i++) {
            nums[i] = (i % 2 == 0) ? sorted[mid--] : sorted[end--];
        }
    }

    public static void main(String[] args) {
        LC0324_WiggleSortII sol = new LC0324_WiggleSortII();
        int[] a = {1, 5, 1, 1, 6, 4};
        sol.wiggleSort(a);
        System.out.println(Arrays.toString(a));
    }
}

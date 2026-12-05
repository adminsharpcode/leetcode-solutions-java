import java.util.*;

/**
 * Problem: 912. Sort an Array
 * Difficulty: Medium
 * Category: Array, Divide and Conquer, Sorting, Merge Sort
 *
 * Algorithm:
 * Guaranteed O(N log N) bottom-up/top-down Merge Sort avoiding worst-case quicksort pivots.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0912_SortAnArray {
    public int[] sortArray(int[] nums) {
        mergeSort(nums, 0, nums.length - 1, new int[nums.length]);
        return nums;
    }

    private void mergeSort(int[] a, int lo, int hi, int[] tmp) {
        if (lo >= hi) return;
        int mid = lo + (hi - lo) / 2;
        mergeSort(a, lo, mid, tmp);
        mergeSort(a, mid + 1, hi, tmp);
        System.arraycopy(a, lo, tmp, lo, hi - lo + 1);
        int i = lo, j = mid + 1, k = lo;
        while (i <= mid && j <= hi) a[k++] = (tmp[i] <= tmp[j]) ? tmp[i++] : tmp[j++];
        while (i <= mid) a[k++] = tmp[i++];
    }

    public static void main(String[] args) {
        LC0912_SortAnArray sol = new LC0912_SortAnArray();
        System.out.println(Arrays.toString(sol.sortArray(new int[]{5,1,1,2,0,0})));
    }
}

import java.util.*;

/**
 * Problem: 315. Count of Smaller Numbers After Self
 * Difficulty: Hard
 * Category: Array, Binary Search, Divide and Conquer, Binary Indexed Tree, Merge Sort
 *
 * Algorithm:
 * Merge Sort over index array accumulating right-half inversion jumps whenever left element merges.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0315_CountSmallerNumbersAfterSelf {
    public List<Integer> countSmaller(int[] nums) {
        int n = nums.length;
        int[] idx = new int[n], tmp = new int[n], counts = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        mergeSort(nums, idx, tmp, counts, 0, n - 1);
        List<Integer> res = new ArrayList<>();
        for (int c : counts) res.add(c);
        return res;
    }

    private void mergeSort(int[] nums, int[] idx, int[] tmp, int[] counts, int lo, int hi) {
        if (lo >= hi) return;
        int mid = lo + (hi - lo) / 2;
        mergeSort(nums, idx, tmp, counts, lo, mid);
        mergeSort(nums, idx, tmp, counts, mid + 1, hi);
        System.arraycopy(idx, lo, tmp, lo, hi - lo + 1);
        int i = lo, j = mid + 1, k = lo, rightSmall = 0;
        while (i <= mid && j <= hi) {
            if (nums[tmp[j]] < nums[tmp[i]]) { rightSmall++; idx[k++] = tmp[j++]; }
            else { counts[tmp[i]] += rightSmall; idx[k++] = tmp[i++]; }
        }
        while (i <= mid) { counts[tmp[i]] += rightSmall; idx[k++] = tmp[i++]; }
        while (j <= hi) idx[k++] = tmp[j++];
    }

    public static void main(String[] args) {
        LC0315_CountSmallerNumbersAfterSelf sol = new LC0315_CountSmallerNumbersAfterSelf();
        System.out.println(sol.countSmaller(new int[]{5, 2, 6, 1})); // [2, 1, 1, 0]
    }
}

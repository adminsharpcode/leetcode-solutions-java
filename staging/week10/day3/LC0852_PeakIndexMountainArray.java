/**
 * Problem: 852. Peak Index in a Mountain Array
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Compare mid slope arr[mid] vs arr[mid + 1] to locate strict mountain peak in O(log N).
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0852_PeakIndexMountainArray {
    public int peakIndexInMountainArray(int[] arr) {
        int lo = 0, hi = arr.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (arr[mid] < arr[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC0852_PeakIndexMountainArray sol = new LC0852_PeakIndexMountainArray();
        System.out.println(sol.peakIndexInMountainArray(new int[]{0, 2, 1, 0})); // 1
    }
}

import java.util.*;

/**
 * Problem: 658. Find K Closest Elements
 * Difficulty: Medium
 * Category: Array, Two Pointers, Binary Search, Sliding Window
 *
 * Algorithm:
 * Binary search left window start in [0, n - k] comparing distance x - arr[mid] vs arr[mid + k] - x.
 *
 * Time Complexity: O(log N + K)
 * Space Complexity: O(1)
 */
public class LC0658_FindKClosestElements {
    public List<Integer> findClosestElements(int[] arr, int k, int x) {
        int lo = 0, hi = arr.length - k;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
            else hi = mid;
        }
        List<Integer> res = new ArrayList<>();
        for (int i = lo; i < lo + k; i++) res.add(arr[i]);
        return res;
    }

    public static void main(String[] args) {
        LC0658_FindKClosestElements sol = new LC0658_FindKClosestElements();
        System.out.println(sol.findClosestElements(new int[]{1,2,3,4,5}, 4, 3)); // [1,2,3,4]
    }
}

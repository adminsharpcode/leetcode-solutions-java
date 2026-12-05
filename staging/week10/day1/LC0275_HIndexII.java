/**
 * Problem: 275. H-Index II
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search sorted ascending citations locating leftmost index i where citations[i] >= n - i.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0275_HIndexII {
    public int hIndex(int[] citations) {
        int n = citations.length, lo = 0, hi = n - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (citations[mid] >= n - mid) hi = mid - 1;
            else lo = mid + 1;
        }
        return n - lo;
    }

    public static void main(String[] args) {
        LC0275_HIndexII sol = new LC0275_HIndexII();
        System.out.println(sol.hIndex(new int[]{0, 1, 3, 5, 6})); // 3
    }
}

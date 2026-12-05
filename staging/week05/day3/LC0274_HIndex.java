/**
 * Problem: 274. H-Index
 * Difficulty: Medium
 * Category: Array, Sorting, Counting Sort
 *
 * Algorithm:
 * Bucket sort citations clamped at n; accumulate counts downward until total >= h.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0274_HIndex {
    public int hIndex(int[] citations) {
        int n = citations.length;
        int[] buckets = new int[n + 1];
        for (int c : citations) buckets[Math.min(c, n)]++;
        int count = 0;
        for (int h = n; h >= 0; h--) {
            count += buckets[h];
            if (count >= h) return h;
        }
        return 0;
    }

    public static void main(String[] args) {
        LC0274_HIndex sol = new LC0274_HIndex();
        System.out.println(sol.hIndex(new int[]{3, 0, 6, 1, 5})); // 3
    }
}

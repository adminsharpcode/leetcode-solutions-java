/**
 * Problem: 477. Total Hamming Distance
 * Difficulty: Medium
 * Category: Array, Math, Bit Manipulation
 *
 * Algorithm:
 * Bit-by-bit count of ones c contributes c * (n - c) pairwise bit differences across 32 positions.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0477_TotalHammingDistance {
    public int totalHammingDistance(int[] nums) {
        int total = 0, n = nums.length;
        for (int b = 0; b < 32; b++) {
            int ones = 0;
            for (int x : nums) ones += (x >> b) & 1;
            total += ones * (n - ones);
        }
        return total;
    }

    public static void main(String[] args) {
        LC0477_TotalHammingDistance sol = new LC0477_TotalHammingDistance();
        System.out.println(sol.totalHammingDistance(new int[]{4, 14, 2})); // 6
    }
}

/**
 * Problem: 1911. Maximum Alternating Subsequence Sum
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Two-state DP tracking max alternating sum ending with an even-indexed (+) or odd-indexed (-) pick.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1911_MaxAlternatingSubseqSum {
    public long maxAlternatingSum(int[] nums) {
        long even = 0, odd = 0;
        for (int x : nums) {
            long nEven = Math.max(even, odd + x);
            long nOdd = Math.max(odd, even - x);
            even = nEven; odd = nOdd;
        }
        return even;
    }

    public static void main(String[] args) {
        LC1911_MaxAlternatingSubseqSum sol = new LC1911_MaxAlternatingSubseqSum();
        System.out.println(sol.maxAlternatingSum(new int[]{4, 2, 5, 3})); // 7
    }
}

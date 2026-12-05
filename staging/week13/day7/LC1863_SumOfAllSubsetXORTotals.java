/**
 * Problem: 1863. Sum of All Subset XOR Totals
 * Difficulty: Easy
 * Category: Array, Math, Backtracking, Bit Manipulation, Combinatorics
 *
 * Algorithm:
 * Every bit set in at least one element appears in half of all 2^N subsets: sum equals (OR_all) << (N - 1).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1863_SumOfAllSubsetXORTotals {
    public int subsetXORSum(int[] nums) {
        int allOr = 0;
        for (int x : nums) allOr |= x;
        return allOr << (nums.length - 1);
    }

    public static void main(String[] args) {
        LC1863_SumOfAllSubsetXORTotals sol = new LC1863_SumOfAllSubsetXORTotals();
        System.out.println(sol.subsetXORSum(new int[]{5, 1, 6})); // 28
    }
}

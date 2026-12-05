/**
 * Problem: 453. Minimum Moves to Equal Array Elements
 * Difficulty: Medium
 * Category: Array, Math
 *
 * Algorithm:
 * Incrementing n - 1 elements is equivalent to decrementing 1 element; total moves = sum(nums[i] - min).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0453_MinMovesEqualArrayElements {
    public int minMoves(int[] nums) {
        int min = Integer.MAX_VALUE;
        for (int n : nums) min = Math.min(min, n);
        int moves = 0;
        for (int n : nums) moves += n - min;
        return moves;
    }

    public static void main(String[] args) {
        LC0453_MinMovesEqualArrayElements sol = new LC0453_MinMovesEqualArrayElements();
        System.out.println(sol.minMoves(new int[]{1, 2, 3})); // 3
    }
}

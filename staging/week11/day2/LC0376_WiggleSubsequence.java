/**
 * Problem: 376. Wiggle Subsequence
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Rolling up and down peak-valley DP tracking longest alternating up/down endings.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0376_WiggleSubsequence {
    public int wiggleMaxLength(int[] nums) {
        int up = 1, down = 1;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] > nums[i - 1]) up = down + 1;
            else if (nums[i] < nums[i - 1]) down = up + 1;
        }
        return Math.max(up, down);
    }

    public static void main(String[] args) {
        LC0376_WiggleSubsequence sol = new LC0376_WiggleSubsequence();
        System.out.println(sol.wiggleMaxLength(new int[]{1,7,4,9,2,5})); // 6
    }
}

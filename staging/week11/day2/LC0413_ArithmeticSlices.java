/**
 * Problem: 413. Arithmetic Slices
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Track consecutive matching difference count cur; increment total by cur whenever three-term progression holds.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0413_ArithmeticSlices {
    public int numberOfArithmeticSlices(int[] nums) {
        int total = 0, cur = 0;
        for (int i = 2; i < nums.length; i++) {
            if (nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]) { cur++; total += cur; }
            else cur = 0;
        }
        return total;
    }

    public static void main(String[] args) {
        LC0413_ArithmeticSlices sol = new LC0413_ArithmeticSlices();
        System.out.println(sol.numberOfArithmeticSlices(new int[]{1, 2, 3, 4})); // 3
    }
}

/**
 * Problem: 665. Non-decreasing Array
 * Difficulty: Medium
 * Category: Array
 *
 * Algorithm:
 * Allow at most one modification: lower nums[i-1] when safe (nums[i-2] <= nums[i]), otherwise raise nums[i].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0665_NonDecreasingArray {
    public boolean checkPossibility(int[] nums) {
        int mods = 0;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] < nums[i - 1]) {
                if (++mods > 1) return false;
                if (i >= 2 && nums[i] < nums[i - 2]) nums[i] = nums[i - 1];
                else nums[i - 1] = nums[i];
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0665_NonDecreasingArray sol = new LC0665_NonDecreasingArray();
        System.out.println(sol.checkPossibility(new int[]{4, 2, 3})); // true
    }
}

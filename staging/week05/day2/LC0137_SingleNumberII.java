/**
 * Problem: 137. Single Number II
 * Difficulty: Medium
 * Category: Array, Bit Manipulation
 *
 * Algorithm:
 * Count modulo-3 occurrences for each bit across 32 positions using two bitmask accumulators.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0137_SingleNumberII {
    public int singleNumber(int[] nums) {
        int ones = 0, twos = 0;
        for (int x : nums) {
            ones = (ones ^ x) & ~twos;
            twos = (twos ^ x) & ~ones;
        }
        return ones;
    }

    public static void main(String[] args) {
        LC0137_SingleNumberII sol = new LC0137_SingleNumberII();
        System.out.println(sol.singleNumber(new int[]{2, 2, 3, 2})); // 3
    }
}

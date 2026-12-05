/**
 * Problem: 136. Single Number
 * Difficulty: Easy
 * Category: Array, Bit Manipulation
 *
 * Algorithm:
 * XOR cancels every paired integer leaving only the unpaired element.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0136_SingleNumber {
    public int singleNumber(int[] nums) {
        int ans = 0;
        for (int x : nums) ans ^= x;
        return ans;
    }

    public static void main(String[] args) {
        LC0136_SingleNumber sol = new LC0136_SingleNumber();
        System.out.println(sol.singleNumber(new int[]{4, 1, 2, 1, 2})); // 4
    }
}

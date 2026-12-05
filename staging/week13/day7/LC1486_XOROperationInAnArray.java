/**
 * Problem: 1486. XOR Operation in an Array
 * Difficulty: Easy
 * Category: Math, Bit Manipulation
 *
 * Algorithm:
 * Accumulate XOR directly across start + 2 * i for 0 <= i < n.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1486_XOROperationInAnArray {
    public int xorOperation(int n, int start) {
        int xor = 0;
        for (int i = 0; i < n; i++) xor ^= (start + 2 * i);
        return xor;
    }

    public static void main(String[] args) {
        LC1486_XOROperationInAnArray sol = new LC1486_XOROperationInAnArray();
        System.out.println(sol.xorOperation(5, 0)); // 8
    }
}

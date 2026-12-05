/**
 * Problem: 461. Hamming Distance
 * Difficulty: Easy
 * Category: Bit Manipulation
 *
 * Algorithm:
 * Compute population count of x ^ y using Integer.bitCount.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0461_HammingDistance {
    public int hammingDistance(int x, int y) {
        return Integer.bitCount(x ^ y);
    }

    public static void main(String[] args) {
        LC0461_HammingDistance sol = new LC0461_HammingDistance();
        System.out.println(sol.hammingDistance(1, 4)); // 2
    }
}

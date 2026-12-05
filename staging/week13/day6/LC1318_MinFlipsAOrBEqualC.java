/**
 * Problem: 1318. Minimum Flips to Make a OR b Equal to c
 * Difficulty: Medium
 * Category: Bit Manipulation
 *
 * Algorithm:
 * Inspect each of 31 bit positions: target 0 requires flipping both set bits; target 1 needs 1 flip if both 0.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC1318_MinFlipsAOrBEqualC {
    public int minFlips(int a, int b, int c) {
        int flips = 0;
        for (int i = 0; i < 31; i++) {
            int ba = (a >> i) & 1, bb = (b >> i) & 1, bc = (c >> i) & 1;
            if (bc == 0) flips += ba + bb;
            else if ((ba | bb) == 0) flips++;
        }
        return flips;
    }

    public static void main(String[] args) {
        LC1318_MinFlipsAOrBEqualC sol = new LC1318_MinFlipsAOrBEqualC();
        System.out.println(sol.minFlips(2, 6, 5)); // 3
    }
}

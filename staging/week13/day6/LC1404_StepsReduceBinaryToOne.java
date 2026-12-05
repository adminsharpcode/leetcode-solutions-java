/**
 * Problem: 1404. Number of Steps to Reduce a Number in Binary Representation to One
 * Difficulty: Medium
 * Category: String, Bit Manipulation
 *
 * Algorithm:
 * Scan binary digits right-to-left down to index 1 propagating carry; odd sum requires +2 steps (add 1 + shift), even takes 1 step.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1404_StepsReduceBinaryToOne {
    public int numSteps(String s) {
        int steps = 0, carry = 0;
        for (int i = s.length() - 1; i > 0; i--) {
            int bit = (s.charAt(i) - '0') + carry;
            if ((bit & 1) == 1) { carry = 1; steps += 2; }
            else steps++;
        }
        return steps + carry;
    }

    public static void main(String[] args) {
        LC1404_StepsReduceBinaryToOne sol = new LC1404_StepsReduceBinaryToOne();
        System.out.println(sol.numSteps("1101")); // 6
    }
}

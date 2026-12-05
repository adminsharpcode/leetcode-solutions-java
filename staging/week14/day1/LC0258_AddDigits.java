/**
 * Problem: 258. Add Digits
 * Difficulty: Easy
 * Category: Math, Simulation, Number Theory
 *
 * Algorithm:
 * Closed-form digital root congruence 1 + (num - 1) % 9 for positive integers in O(1) time.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0258_AddDigits {
    public int addDigits(int num) {
        return num == 0 ? 0 : 1 + (num - 1) % 9;
    }

    public static void main(String[] args) {
        LC0258_AddDigits sol = new LC0258_AddDigits();
        System.out.println(sol.addDigits(38)); // 2
    }
}

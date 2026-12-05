/**
 * Problem: 1025. Divisor Game
 * Difficulty: Easy
 * Category: Math, Dynamic Programming, Brainteaser, Game Theory
 *
 * Algorithm:
 * Game parity DP confirming Alice wins iff initial integer n is even.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC1025_DivisorGame {
    public boolean divisorGame(int n) {
        return (n & 1) == 0;
    }

    public static void main(String[] args) {
        LC1025_DivisorGame sol = new LC1025_DivisorGame();
        System.out.println(sol.divisorGame(2)); // true
        System.out.println(sol.divisorGame(3)); // false
    }
}

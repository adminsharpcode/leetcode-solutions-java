/**
 * Problem: 292. Nim Game
 * Difficulty: Easy
 * Category: Math, Brainteaser, Game Theory
 *
 * Algorithm:
 * First player wins iff n is not divisible by 4 (losing positions occur solely at multiples of 4).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0292_NimGame {
    public boolean canWinNim(int n) {
        return n % 4 != 0;
    }

    public static void main(String[] args) {
        LC0292_NimGame sol = new LC0292_NimGame();
        System.out.println(sol.canWinNim(4)); // false
        System.out.println(sol.canWinNim(5)); // true
    }
}

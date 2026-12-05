/**
 * Problem: 650. 2 Keys Keyboard
 * Difficulty: Medium
 * Category: Math, Dynamic Programming
 *
 * Algorithm:
 * Minimum Copy+Paste operations equal the sum of prime factors of n.
 *
 * Time Complexity: O(sqrt N)
 * Space Complexity: O(1)
 */
public class LC0650_TwoKeysKeyboard {
    public int minSteps(int n) {
        int ops = 0;
        for (int d = 2; n > 1; d++) {
            while (n % d == 0) { ops += d; n /= d; }
        }
        return ops;
    }

    public static void main(String[] args) {
        LC0650_TwoKeysKeyboard sol = new LC0650_TwoKeysKeyboard();
        System.out.println(sol.minSteps(6)); // 5
    }
}

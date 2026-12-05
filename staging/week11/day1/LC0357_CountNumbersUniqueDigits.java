/**
 * Problem: 357. Count Numbers with Unique Digits
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Backtracking
 *
 * Algorithm:
 * Permutations formula counting k-digit unique-digit integers for k = 1..n.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0357_CountNumbersUniqueDigits {
    public int countNumbersWithUniqueDigits(int n) {
        if (n == 0) return 1;
        int total = 10, avail = 9, cur = 9;
        for (int len = 2; len <= n && avail > 0; len++) {
            cur *= avail--;
            total += cur;
        }
        return total;
    }

    public static void main(String[] args) {
        LC0357_CountNumbersUniqueDigits sol = new LC0357_CountNumbersUniqueDigits();
        System.out.println(sol.countNumbersWithUniqueDigits(2)); // 91
    }
}

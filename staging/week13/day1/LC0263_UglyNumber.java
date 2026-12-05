/**
 * Problem: 263. Ugly Number
 * Difficulty: Easy
 * Category: Math
 *
 * Algorithm:
 * Repeatedly divide positive integer n by prime factors 2, 3, and 5; ugly iff remainder reaches 1.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0263_UglyNumber {
    public boolean isUgly(int n) {
        if (n <= 0) return false;
        for (int p : new int[]{2, 3, 5}) {
            while (n % p == 0) n /= p;
        }
        return n == 1;
    }

    public static void main(String[] args) {
        LC0263_UglyNumber sol = new LC0263_UglyNumber();
        System.out.println(sol.isUgly(14)); // false
        System.out.println(sol.isUgly(6));  // true
    }
}

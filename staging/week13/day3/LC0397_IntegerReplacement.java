/**
 * Problem: 397. Integer Replacement
 * Difficulty: Medium
 * Category: Dynamic Programming, Greedy, Bit Manipulation
 *
 * Algorithm:
 * Use long n to avoid overflow; halve even numbers and pick +/- 1 on odd numbers to clear bit 1 (except n == 3).
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0397_IntegerReplacement {
    public int integerReplacement(int n) {
        long x = n;
        int steps = 0;
        while (x > 1) {
            if ((x & 1) == 0) x >>= 1;
            else if (x == 3 || (x & 3) == 1) x--;
            else x++;
            steps++;
        }
        return steps;
    }

    public static void main(String[] args) {
        LC0397_IntegerReplacement sol = new LC0397_IntegerReplacement();
        System.out.println(sol.integerReplacement(8)); // 3
        System.out.println(sol.integerReplacement(7)); // 4
    }
}

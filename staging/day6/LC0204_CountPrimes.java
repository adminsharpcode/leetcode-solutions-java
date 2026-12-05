import java.util.*;

/**
 * Problem: 204. Count Primes
 * Difficulty: Medium
 * Category: Array, Math, Enumeration, Number Theory
 *
 * Algorithm:
 * Sieve of Eratosthenes marking composite multiples starting at i * i for each prime i < sqrt(n).
 *
 * Time Complexity: O(N log log N)
 * Space Complexity: O(N)
 */
public class LC0204_CountPrimes {

    public int countPrimes(int n) {
        if (n <= 2) return 0;
        boolean[] isComposite = new boolean[n];
        for (int i = 2; i * i < n; i++) {
            if (!isComposite[i]) {
                for (int j = i * i; j < n; j += i) isComposite[j] = true;
            }
        }
        int count = 0;
        for (int i = 2; i < n; i++) {
            if (!isComposite[i]) count++;
        }
        return count;
    }

    public static void main(String[] args) {
        LC0204_CountPrimes sol = new LC0204_CountPrimes();
        System.out.println(sol.countPrimes(10)); // 4
    }
}

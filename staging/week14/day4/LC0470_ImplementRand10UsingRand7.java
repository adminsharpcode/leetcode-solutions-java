import java.util.*;

/**
 * Problem: 470. Implement Rand10() Using Rand7()
 * Difficulty: Medium
 * Category: Math, Rejection Sampling, Randomized
 *
 * Algorithm:
 * Rejection sampling mapping (rand7() - 1) * 7 + rand7() onto [1..40] modulo 10 for exact uniformity.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0470_ImplementRand10UsingRand7 {
    private final Random rng = new Random();
    private int rand7() { return rng.nextInt(7) + 1; }

    public int rand10() {
        while (true) {
            int val = (rand7() - 1) * 7 + rand7();
            if (val <= 40) return (val - 1) % 10 + 1;
        }
    }

    public static void main(String[] args) {
        LC0470_ImplementRand10UsingRand7 sol = new LC0470_ImplementRand10UsingRand7();
        System.out.println(sol.rand10());
    }
}

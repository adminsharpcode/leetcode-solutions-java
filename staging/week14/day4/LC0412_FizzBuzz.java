import java.util.*;

/**
 * Problem: 412. Fizz Buzz
 * Difficulty: Easy
 * Category: Math, String, Simulation
 *
 * Algorithm:
 * Check divisibility by 15, 3, and 5 across 1..n building string outputs cleanly.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0412_FizzBuzz {
    public List<String> fizzBuzz(int n) {
        List<String> res = new ArrayList<>();
        for (int i = 1; i <= n; i++) {
            if (i % 15 == 0) res.add("FizzBuzz");
            else if (i % 3 == 0) res.add("Fizz");
            else if (i % 5 == 0) res.add("Buzz");
            else res.add(String.valueOf(i));
        }
        return res;
    }

    public static void main(String[] args) {
        LC0412_FizzBuzz sol = new LC0412_FizzBuzz();
        System.out.println(sol.fizzBuzz(5));
    }
}

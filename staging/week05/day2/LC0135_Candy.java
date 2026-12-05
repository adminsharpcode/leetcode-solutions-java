import java.util.*;

/**
 * Problem: 135. Candy
 * Difficulty: Hard
 * Category: Array, Greedy
 *
 * Algorithm:
 * Two greedy passes: left-to-right raises candies on rising ratings, right-to-left reconciles falling neighbors.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0135_Candy {
    public int candy(int[] ratings) {
        int n = ratings.length;
        int[] c = new int[n];
        Arrays.fill(c, 1);
        for (int i = 1; i < n; i++) {
            if (ratings[i] > ratings[i - 1]) c[i] = c[i - 1] + 1;
        }
        for (int i = n - 2; i >= 0; i--) {
            if (ratings[i] > ratings[i + 1]) c[i] = Math.max(c[i], c[i + 1] + 1);
        }
        int total = 0;
        for (int x : c) total += x;
        return total;
    }

    public static void main(String[] args) {
        LC0135_Candy sol = new LC0135_Candy();
        System.out.println(sol.candy(new int[]{1, 0, 2})); // 5
    }
}

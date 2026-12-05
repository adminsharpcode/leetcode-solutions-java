import java.util.*;

/**
 * Problem: 354. Russian Doll Envelopes
 * Difficulty: Hard
 * Category: Array, Binary Search, Dynamic Programming, Sorting
 *
 * Algorithm:
 * Sort width ascending and height descending on ties, then compute LIS over heights via binary search.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0354_RussianDollEnvelopes {
    public int maxEnvelopes(int[][] envelopes) {
        Arrays.sort(envelopes, (a, b) -> a[0] != b[0] ? a[0] - b[0] : b[1] - a[1]);
        int[] tails = new int[envelopes.length];
        int len = 0;
        for (int[] env : envelopes) {
            int idx = Arrays.binarySearch(tails, 0, len, env[1]);
            if (idx < 0) idx = -(idx + 1);
            tails[idx] = env[1];
            if (idx == len) len++;
        }
        return len;
    }

    public static void main(String[] args) {
        LC0354_RussianDollEnvelopes sol = new LC0354_RussianDollEnvelopes();
        System.out.println(sol.maxEnvelopes(new int[][]{{5,4},{6,4},{6,7},{2,3}})); // 3
    }
}

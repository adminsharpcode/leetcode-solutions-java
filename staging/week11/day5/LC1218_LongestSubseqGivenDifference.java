import java.util.*;

/**
 * Problem: 1218. Longest Arithmetic Subsequence of Given Difference
 * Difficulty: Medium
 * Category: Array, Hash Table, Dynamic Programming
 *
 * Algorithm:
 * HashMap stores longest subsequence ending at value x via dp.getOrDefault(x - difference, 0) + 1.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1218_LongestSubseqGivenDifference {
    public int longestSubsequence(int[] arr, int difference) {
        Map<Integer, Integer> dp = new HashMap<>();
        int best = 0;
        for (int x : arr) {
            int len = dp.getOrDefault(x - difference, 0) + 1;
            dp.put(x, len);
            best = Math.max(best, len);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1218_LongestSubseqGivenDifference sol = new LC1218_LongestSubseqGivenDifference();
        System.out.println(sol.longestSubsequence(new int[]{1,5,7,8,5,3,4,2,1}, -2)); // 4
    }
}

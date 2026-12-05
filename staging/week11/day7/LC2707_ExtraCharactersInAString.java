import java.util.*;

/**
 * Problem: 2707. Extra Characters in a String
 * Difficulty: Medium
 * Category: Array, Hash Table, String, Dynamic Programming, Trie
 *
 * Algorithm:
 * DP minimizing leftover characters over substrings s[j..i) matching a HashSet dictionary.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N + D)
 */
public class LC2707_ExtraCharactersInAString {
    public int minExtraChar(String s, String[] dictionary) {
        Set<String> dict = new HashSet<>(Arrays.asList(dictionary));
        int n = s.length();
        int[] dp = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            dp[i] = dp[i - 1] + 1;
            for (int j = 0; j < i; j++) {
                if (dict.contains(s.substring(j, i))) dp[i] = Math.min(dp[i], dp[j]);
            }
        }
        return dp[n];
    }

    public static void main(String[] args) {
        LC2707_ExtraCharactersInAString sol = new LC2707_ExtraCharactersInAString();
        System.out.println(sol.minExtraChar("leetscode", new String[]{"leet","code","leetcode"})); // 1
    }
}

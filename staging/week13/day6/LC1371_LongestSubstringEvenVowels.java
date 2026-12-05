import java.util.*;

/**
 * Problem: 1371. Find the Longest Substring Containing Vowels in Even Counts
 * Difficulty: Medium
 * Category: Hash Table, String, Bit Manipulation, Prefix Sum
 *
 * Algorithm:
 * Encode 5 vowel parities into a 5-bit prefix XOR mask and record earliest occurrence index for each mask [0..31].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1371_LongestSubstringEvenVowels {
    public int findTheLongestSubstring(String s) {
        int[] first = new int[32];
        Arrays.fill(first, -2);
        first[0] = -1;
        int mask = 0, best = 0;
        String vowels = "aeiou";
        for (int i = 0; i < s.length(); i++) {
            int v = vowels.indexOf(s.charAt(i));
            if (v >= 0) mask ^= (1 << v);
            if (first[mask] == -2) first[mask] = i;
            else best = Math.max(best, i - first[mask]);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1371_LongestSubstringEvenVowels sol = new LC1371_LongestSubstringEvenVowels();
        System.out.println(sol.findTheLongestSubstring("eleetminicoworoep")); // 13
    }
}

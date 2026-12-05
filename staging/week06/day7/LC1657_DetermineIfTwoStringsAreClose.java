import java.util.*;

/**
 * Problem: 1657. Determine if Two Strings Are Close
 * Difficulty: Medium
 * Category: Hash Table, String, Sorting, Counting
 *
 * Algorithm:
 * Strings are close iff they share identical distinct letter sets and identical sorted frequency multisets.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1657_DetermineIfTwoStringsAreClose {
    public boolean closeStrings(String word1, String word2) {
        if (word1.length() != word2.length()) return false;
        int[] f1 = new int[26], f2 = new int[26];
        for (char c : word1.toCharArray()) f1[c - 'a']++;
        for (char c : word2.toCharArray()) f2[c - 'a']++;
        for (int i = 0; i < 26; i++) {
            if ((f1[i] == 0) != (f2[i] == 0)) return false;
        }
        Arrays.sort(f1);
        Arrays.sort(f2);
        return Arrays.equals(f1, f2);
    }

    public static void main(String[] args) {
        LC1657_DetermineIfTwoStringsAreClose sol = new LC1657_DetermineIfTwoStringsAreClose();
        System.out.println(sol.closeStrings("cabbba", "abbccc")); // true
    }
}

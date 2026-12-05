import java.util.*;

/**
 * Problem: 438. Find All Anagrams in a String
 * Difficulty: Medium
 * Category: Hash Table, String, Sliding Window
 *
 * Algorithm:
 * Fixed-size frequency window comparing 26-bucket character counts across s and p.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0438_FindAllAnagramsInAString {
    public List<Integer> findAnagrams(String s, String p) {
        List<Integer> res = new ArrayList<>();
        if (s.length() < p.length()) return res;
        int[] pCnt = new int[26], wCnt = new int[26];
        for (int i = 0; i < p.length(); i++) {
            pCnt[p.charAt(i) - 'a']++;
            wCnt[s.charAt(i) - 'a']++;
        }
        if (Arrays.equals(pCnt, wCnt)) res.add(0);
        for (int i = p.length(); i < s.length(); i++) {
            wCnt[s.charAt(i) - 'a']++;
            wCnt[s.charAt(i - p.length()) - 'a']--;
            if (Arrays.equals(pCnt, wCnt)) res.add(i - p.length() + 1);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0438_FindAllAnagramsInAString sol = new LC0438_FindAllAnagramsInAString();
        System.out.println(sol.findAnagrams("cbaebabacd", "abc")); // [0, 6]
    }
}

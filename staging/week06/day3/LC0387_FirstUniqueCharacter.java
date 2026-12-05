/**
 * Problem: 387. First Unique Character in a String
 * Difficulty: Easy
 * Category: Hash Table, String, Counting
 *
 * Algorithm:
 * Count occurrences in a 26-slot array, then return earliest index with count 1.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0387_FirstUniqueCharacter {
    public int firstUniqChar(String s) {
        int[] freq = new int[26];
        for (int i = 0; i < s.length(); i++) freq[s.charAt(i) - 'a']++;
        for (int i = 0; i < s.length(); i++) if (freq[s.charAt(i) - 'a'] == 1) return i;
        return -1;
    }

    public static void main(String[] args) {
        LC0387_FirstUniqueCharacter sol = new LC0387_FirstUniqueCharacter();
        System.out.println(sol.firstUniqChar("loveleetcode")); // 2
    }
}

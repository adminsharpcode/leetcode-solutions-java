/**
 * Problem: 383. Ransom Note
 * Difficulty: Easy
 * Category: Hash Table, String, Counting
 *
 * Algorithm:
 * Count 26 lowercase frequencies in magazine and decrement per letter in ransomNote.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(1)
 */
public class LC0383_RansomNote {
    public boolean canConstruct(String ransomNote, String magazine) {
        int[] freq = new int[26];
        for (char c : magazine.toCharArray()) freq[c - 'a']++;
        for (char c : ransomNote.toCharArray()) {
            if (--freq[c - 'a'] < 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0383_RansomNote sol = new LC0383_RansomNote();
        System.out.println(sol.canConstruct("aa", "aab")); // true
    }
}

/**
 * Problem: 953. Verifying an Alien Dictionary
 * Difficulty: Easy
 * Category: Array, Hash Table, String
 *
 * Algorithm:
 * Map custom alphabet indices to rank[26] and verify adjacent words respect lexicographic order.
 *
 * Time Complexity: O(C)
 * Space Complexity: O(1)
 */
public class LC0953_VerifyingAnAlienDictionary {
    public boolean isAlienSorted(String[] words, String order) {
        int[] rank = new int[26];
        for (int i = 0; i < order.length(); i++) rank[order.charAt(i) - 'a'] = i;
        for (int i = 0; i < words.length - 1; i++) {
            if (!inOrder(words[i], words[i + 1], rank)) return false;
        }
        return true;
    }

    private boolean inOrder(String a, String b, int[] rank) {
        int len = Math.min(a.length(), b.length());
        for (int i = 0; i < len; i++) {
            if (a.charAt(i) != b.charAt(i)) return rank[a.charAt(i) - 'a'] < rank[b.charAt(i) - 'a'];
        }
        return a.length() <= b.length();
    }

    public static void main(String[] args) {
        LC0953_VerifyingAnAlienDictionary sol = new LC0953_VerifyingAnAlienDictionary();
        System.out.println(sol.isAlienSorted(new String[]{"hello","leetcode"}, "hlabcdefgijkmnopqrstuvwxyz"));
    }
}

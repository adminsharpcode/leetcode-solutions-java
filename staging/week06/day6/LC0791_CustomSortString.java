/**
 * Problem: 791. Custom Sort String
 * Difficulty: Medium
 * Category: Hash Table, String, Sorting
 *
 * Algorithm:
 * Count letters of s, append letters matching order first, then append all leftover letters.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0791_CustomSortString {
    public String customSortString(String order, String s) {
        int[] cnt = new int[26];
        for (char c : s.toCharArray()) cnt[c - 'a']++;
        StringBuilder sb = new StringBuilder();
        for (char c : order.toCharArray()) {
            while (cnt[c - 'a']-- > 0) sb.append(c);
        }
        for (int c = 0; c < 26; c++) {
            while (cnt[c]-- > 0) sb.append((char) ('a' + c));
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0791_CustomSortString sol = new LC0791_CustomSortString();
        System.out.println(sol.customSortString("cba", "abcd")); // cbad
    }
}

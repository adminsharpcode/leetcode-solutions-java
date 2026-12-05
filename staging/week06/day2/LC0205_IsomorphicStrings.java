/**
 * Problem: 205. Isomorphic Strings
 * Difficulty: Easy
 * Category: Hash Table, String
 *
 * Algorithm:
 * Maintain parallel arrays recording last seen 1-based position of each ASCII character in s and t.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0205_IsomorphicStrings {
    public boolean isIsomorphic(String s, String t) {
        int[] m1 = new int[256], m2 = new int[256];
        for (int i = 0; i < s.length(); i++) {
            if (m1[s.charAt(i)] != m2[t.charAt(i)]) return false;
            m1[s.charAt(i)] = i + 1;
            m2[t.charAt(i)] = i + 1;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0205_IsomorphicStrings sol = new LC0205_IsomorphicStrings();
        System.out.println(sol.isIsomorphic("egg", "add")); // true
    }
}

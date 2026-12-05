import java.util.*;

/**
 * Problem: 249. Group Shifted Strings
 * Difficulty: Medium
 * Category: Array, Hash Table, String
 *
 * Algorithm:
 * Normalize each string by shifting every character relative to its first character modulo 26.
 *
 * Time Complexity: O(N * L)
 * Space Complexity: O(N * L)
 */
public class LC0249_GroupShiftedStrings {
    public List<List<String>> groupStrings(String[] strings) {
        Map<String, List<String>> map = new HashMap<>();
        for (String s : strings) {
            StringBuilder key = new StringBuilder();
            int base = s.charAt(0);
            for (int i = 0; i < s.length(); i++) {
                key.append((s.charAt(i) - base + 26) % 26).append(',');
            }
            map.computeIfAbsent(key.toString(), k -> new ArrayList<>()).add(s);
        }
        return new ArrayList<>(map.values());
    }

    public static void main(String[] args) {
        LC0249_GroupShiftedStrings sol = new LC0249_GroupShiftedStrings();
        System.out.println(sol.groupStrings(new String[]{"abc","bcd","acef","xyz","az","ba","a","z"}));
    }
}

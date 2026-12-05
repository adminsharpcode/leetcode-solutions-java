import java.util.*;

/**
 * Problem: 187. Repeated DNA Sequences
 * Difficulty: Medium
 * Category: Hash Table, String, Bit Manipulation, Sliding Window
 *
 * Algorithm:
 * Track 10-letter substrings across seen and repeated HashSets in one linear sweep.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0187_RepeatedDNASequences {
    public List<String> findRepeatedDnaSequences(String s) {
        Set<String> seen = new HashSet<>(), dup = new HashSet<>();
        for (int i = 0; i <= s.length() - 10; i++) {
            String sub = s.substring(i, i + 10);
            if (!seen.add(sub)) dup.add(sub);
        }
        return new ArrayList<>(dup);
    }

    public static void main(String[] args) {
        LC0187_RepeatedDNASequences sol = new LC0187_RepeatedDNASequences();
        System.out.println(sol.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"));
    }
}

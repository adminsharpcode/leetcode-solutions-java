import java.util.*;

/**
 * Problem: 290. Word Pattern
 * Difficulty: Easy
 * Category: Hash Table, String
 *
 * Algorithm:
 * Maintain bidirectional bijection between pattern characters and whitespace-split words.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0290_WordPattern {
    public boolean wordPattern(String pattern, String s) {
        String[] words = s.split(" ");
        if (words.length != pattern.length()) return false;
        Map<Object, Integer> idxMap = new HashMap<>();
        for (int i = 0; i < words.length; i++) {
            Integer a = idxMap.put(pattern.charAt(i), i);
            Integer b = idxMap.put(words[i], i);
            if (!Objects.equals(a, b)) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0290_WordPattern sol = new LC0290_WordPattern();
        System.out.println(sol.wordPattern("abba", "dog cat cat dog")); // true
    }
}

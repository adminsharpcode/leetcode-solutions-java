import java.util.*;

/**
 * Problem: 87. Scramble String
 * Difficulty: Hard
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Memoized recursion with character frequency pruning testing unswapped and swapped splits at length k.
 *
 * Time Complexity: O(N^4)
 * Space Complexity: O(N^3)
 */
public class LC0087_ScrambleString {
    private final Map<String, Boolean> memo = new HashMap<>();

    public boolean isScramble(String s1, String s2) {
        if (s1.equals(s2)) return true;
        String key = s1 + "|" + s2;
        if (memo.containsKey(key)) return memo.get(key);
        int n = s1.length();
        int[] cnt = new int[26];
        for (int i = 0; i < n; i++) { cnt[s1.charAt(i) - 'a']++; cnt[s2.charAt(i) - 'a']--; }
        for (int x : cnt) if (x != 0) { memo.put(key, false); return false; }

        for (int k = 1; k < n; k++) {
            boolean noSwap = isScramble(s1.substring(0, k), s2.substring(0, k)) && isScramble(s1.substring(k), s2.substring(k));
            boolean swap = isScramble(s1.substring(0, k), s2.substring(n - k)) && isScramble(s1.substring(k), s2.substring(0, n - k));
            if (noSwap || swap) { memo.put(key, true); return true; }
        }
        memo.put(key, false);
        return false;
    }

    public static void main(String[] args) {
        LC0087_ScrambleString sol = new LC0087_ScrambleString();
        System.out.println(sol.isScramble("great", "rgeat")); // true
    }
}

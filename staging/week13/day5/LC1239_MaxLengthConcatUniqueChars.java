import java.util.*;

/**
 * Problem: 1239. Maximum Length of a Concatenated String with Unique Characters
 * Difficulty: Medium
 * Category: Array, String, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * Filter valid unique-character words to 26-bit masks and backtrack disjoint bitmask combinations maximizing length.
 *
 * Time Complexity: O(2^N)
 * Space Complexity: O(N)
 */
public class LC1239_MaxLengthConcatUniqueChars {
    public int maxLength(List<String> arr) {
        List<Integer> masks = new ArrayList<>();
        masks.add(0);
        int best = 0;
        for (String s : arr) {
            int mask = 0; boolean dup = false;
            for (char c : s.toCharArray()) {
                int bit = 1 << (c - 'a');
                if ((mask & bit) != 0) { dup = true; break; }
                mask |= bit;
            }
            if (dup) continue;
            int curSize = masks.size();
            for (int i = 0; i < curSize; i++) {
                int m = masks.get(i);
                if ((m & mask) == 0) {
                    int combined = m | mask;
                    masks.add(combined);
                    best = Math.max(best, Integer.bitCount(combined));
                }
            }
        }
        return best;
    }

    public static void main(String[] args) {
        LC1239_MaxLengthConcatUniqueChars sol = new LC1239_MaxLengthConcatUniqueChars();
        System.out.println(sol.maxLength(Arrays.asList("un","iq","ue"))); // 4
    }
}

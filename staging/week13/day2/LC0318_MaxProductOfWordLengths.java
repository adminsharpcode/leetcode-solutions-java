/**
 * Problem: 318. Maximum Product of Word Lengths
 * Difficulty: Medium
 * Category: Array, String, Bit Manipulation
 *
 * Algorithm:
 * Encode each word's letter set into a 26-bit integer mask; disjoint masks satisfy (mask[i] & mask[j]) == 0.
 *
 * Time Complexity: O(N^2 + L)
 * Space Complexity: O(N)
 */
public class LC0318_MaxProductOfWordLengths {
    public int maxProduct(String[] words) {
        int n = words.length;
        int[] masks = new int[n];
        for (int i = 0; i < n; i++) {
            for (char c : words[i].toCharArray()) masks[i] |= 1 << (c - 'a');
        }
        int best = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if ((masks[i] & masks[j]) == 0) best = Math.max(best, words[i].length() * words[j].length());
            }
        }
        return best;
    }

    public static void main(String[] args) {
        LC0318_MaxProductOfWordLengths sol = new LC0318_MaxProductOfWordLengths();
        System.out.println(sol.maxProduct(new String[]{"abcw","baz","foo","bar","xtfn","abcdef"})); // 16
    }
}

import java.util.*;

/**
 * Problem: 784. Letter Case Permutation
 * Difficulty: Medium
 * Category: String, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * DFS branching lowercase/uppercase via bit toggle (c ^= 32) on alphabetic characters.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0784_LetterCasePermutation {
    public List<String> letterCasePermutation(String s) {
        List<String> res = new ArrayList<>();
        dfs(s.toCharArray(), 0, res);
        return res;
    }

    private void dfs(char[] arr, int idx, List<String> res) {
        if (idx == arr.length) { res.add(new String(arr)); return; }
        dfs(arr, idx + 1, res);
        if (Character.isLetter(arr[idx])) {
            arr[idx] ^= 32;
            dfs(arr, idx + 1, res);
            arr[idx] ^= 32;
        }
    }

    public static void main(String[] args) {
        LC0784_LetterCasePermutation sol = new LC0784_LetterCasePermutation();
        System.out.println(sol.letterCasePermutation("a1b2"));
    }
}

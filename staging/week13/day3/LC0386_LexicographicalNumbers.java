import java.util.*;

/**
 * Problem: 386. Lexicographical Numbers
 * Difficulty: Medium
 * Category: Depth-First Search, Trie
 *
 * Algorithm:
 * Iterative O(1)-space 10-ary tree walk multiplying by 10 when <= n, otherwise dividing trailing 9s and incrementing.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0386_LexicographicalNumbers {
    public List<Integer> lexicalOrder(int n) {
        List<Integer> res = new ArrayList<>();
        int cur = 1;
        for (int i = 0; i < n; i++) {
            res.add(cur);
            if (cur * 10 <= n) cur *= 10;
            else {
                while (cur % 10 == 9 || cur + 1 > n) cur /= 10;
                cur++;
            }
        }
        return res;
    }

    public static void main(String[] args) {
        LC0386_LexicographicalNumbers sol = new LC0386_LexicographicalNumbers();
        System.out.println(sol.lexicalOrder(13));
    }
}

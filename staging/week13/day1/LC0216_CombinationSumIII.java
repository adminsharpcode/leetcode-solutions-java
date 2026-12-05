import java.util.*;

/**
 * Problem: 216. Combination Sum III
 * Difficulty: Medium
 * Category: Array, Backtracking
 *
 * Algorithm:
 * Backtrack over digits 1..9 collecting distinct k-element subsets summing exactly to n.
 *
 * Time Complexity: O(C(9, K))
 * Space Complexity: O(K)
 */
public class LC0216_CombinationSumIII {
    public List<List<Integer>> combinationSum3(int k, int n) {
        List<List<Integer>> res = new ArrayList<>();
        dfs(1, k, n, new ArrayList<>(), res);
        return res;
    }

    private void dfs(int start, int k, int rem, List<Integer> cur, List<List<Integer>> res) {
        if (cur.size() == k) { if (rem == 0) res.add(new ArrayList<>(cur)); return; }
        for (int d = start; d <= 9 && d <= rem; d++) {
            cur.add(d);
            dfs(d + 1, k, rem - d, cur, res);
            cur.remove(cur.size() - 1);
        }
    }

    public static void main(String[] args) {
        LC0216_CombinationSumIII sol = new LC0216_CombinationSumIII();
        System.out.println(sol.combinationSum3(3, 9));
    }
}

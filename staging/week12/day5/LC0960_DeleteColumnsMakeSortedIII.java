import java.util.*;

/**
 * Problem: 960. Delete Columns to Make Sorted III
 * Difficulty: Hard
 * Category: Array, String, Dynamic Programming
 *
 * Algorithm:
 * Longest Increasing Subsequence over column indices where column j <= column i across all rows.
 *
 * Time Complexity: O(M * N^2)
 * Space Complexity: O(N)
 */
public class LC0960_DeleteColumnsMakeSortedIII {
    public int minDeletionSize(String[] strs) {
        int n = strs[0].length(), bestKeep = 1;
        int[] dp = new int[n];
        Arrays.fill(dp, 1);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                boolean ok = true;
                for (String s : strs) if (s.charAt(j) > s.charAt(i)) { ok = false; break; }
                if (ok) dp[i] = Math.max(dp[i], dp[j] + 1);
            }
            bestKeep = Math.max(bestKeep, dp[i]);
        }
        return n - bestKeep;
    }

    public static void main(String[] args) {
        LC0960_DeleteColumnsMakeSortedIII sol = new LC0960_DeleteColumnsMakeSortedIII();
        System.out.println(sol.minDeletionSize(new String[]{"babca","bbazb"})); // 3
    }
}

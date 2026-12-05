import java.util.*;

/**
 * Problem: 1626. Best Team With No Conflicts
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Sorting
 *
 * Algorithm:
 * Sort players by age ascending then score ascending; compute Maximum Weight Increasing Subsequence by score.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1626_BestTeamWithNoConflicts {
    public int bestTeamScore(int[] scores, int[] ages) {
        int n = scores.length;
        int[][] p = new int[n][2];
        for (int i = 0; i < n; i++) p[i] = new int[]{ages[i], scores[i]};
        Arrays.sort(p, (a, b) -> a[0] != b[0] ? a[0] - b[0] : a[1] - b[1]);
        int[] dp = new int[n];
        int best = 0;
        for (int i = 0; i < n; i++) {
            dp[i] = p[i][1];
            for (int j = 0; j < i; j++) {
                if (p[j][1] <= p[i][1]) dp[i] = Math.max(dp[i], dp[j] + p[i][1]);
            }
            best = Math.max(best, dp[i]);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1626_BestTeamWithNoConflicts sol = new LC1626_BestTeamWithNoConflicts();
        System.out.println(sol.bestTeamScore(new int[]{1,3,5,10,15}, new int[]{1,2,3,4,5})); // 34
    }
}

import java.util.*;

/**
 * Problem: 691. Stickers to Spell Word
 * Difficulty: Hard
 * Category: Array, String, Dynamic Programming, Backtracking, Bitmask
 *
 * Algorithm:
 * BFS / Bitmask DP over covered character indices applying stickers covering the lowest missing character first.
 *
 * Time Complexity: O(2^T * N * L)
 * Space Complexity: O(2^T)
 */
public class LC0691_StickersToSpellWord {
    public int minStickers(String[] stickers, String target) {
        int m = target.length(), full = (1 << m) - 1;
        int[][] stCounts = new int[stickers.length][26];
        for (int i = 0; i < stickers.length; i++)
            for (char c : stickers[i].toCharArray()) stCounts[i][c - 'a']++;
        int[] dp = new int[1 << m];
        Arrays.fill(dp, -1); dp[0] = 0;
        for (int mask = 0; mask < full; mask++) {
            if (dp[mask] == -1) continue;
            int firstMissing = 0;
            while (((mask >> firstMissing) & 1) == 1) firstMissing++;
            char need = target.charAt(firstMissing);
            for (int[] sc : stCounts) {
                if (sc[need - 'a'] == 0) continue;
                int[] avail = sc.clone();
                int nextMask = mask;
                for (int j = 0; j < m; j++) {
                    if (((nextMask >> j) & 1) == 0 && avail[target.charAt(j) - 'a'] > 0) {
                        avail[target.charAt(j) - 'a']--;
                        nextMask |= 1 << j;
                    }
                }
                if (dp[nextMask] == -1 || dp[mask] + 1 < dp[nextMask]) dp[nextMask] = dp[mask] + 1;
            }
        }
        return dp[full];
    }

    public static void main(String[] args) {
        LC0691_StickersToSpellWord sol = new LC0691_StickersToSpellWord();
        System.out.println(sol.minStickers(new String[]{"with","example","science"}, "thehat")); // 3
    }
}

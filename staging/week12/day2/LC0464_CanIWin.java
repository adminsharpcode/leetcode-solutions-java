import java.util.*;

/**
 * Problem: 464. Can I Win
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Bit Manipulation, Memoization, Game Theory
 *
 * Algorithm:
 * Minimax Game DP memoizing used-number bitmask against remaining target total.
 *
 * Time Complexity: O(2^N * N)
 * Space Complexity: O(2^N)
 */
public class LC0464_CanIWin {
    public boolean canIWin(int maxChoosableInteger, int desiredTotal) {
        if (desiredTotal <= 0) return true;
        if (maxChoosableInteger * (maxChoosableInteger + 1) / 2 < desiredTotal) return false;
        return dfs(maxChoosableInteger, desiredTotal, 0, new HashMap<>());
    }

    private boolean dfs(int maxN, int rem, int mask, Map<Integer, Boolean> memo) {
        if (memo.containsKey(mask)) return memo.get(mask);
        for (int i = 1; i <= maxN; i++) {
            int bit = 1 << (i - 1);
            if ((mask & bit) == 0) {
                if (i >= rem || !dfs(maxN, rem - i, mask | bit, memo)) {
                    memo.put(mask, true);
                    return true;
                }
            }
        }
        memo.put(mask, false);
        return false;
    }

    public static void main(String[] args) {
        LC0464_CanIWin sol = new LC0464_CanIWin();
        System.out.println(sol.canIWin(10, 11)); // false
    }
}

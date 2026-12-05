import java.util.*;

/**
 * Problem: 473. Matchsticks to Square
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Backtracking, Bit Manipulation, Bitmask
 *
 * Algorithm:
 * Sort matchsticks descending and backtrack placement into 4 equal side buckets pruning identical failed buckets.
 *
 * Time Complexity: O(4^N)
 * Space Complexity: O(N)
 */
public class LC0473_MatchsticksToSquare {
    public boolean makesquare(int[] matchsticks) {
        int sum = 0;
        for (int m : matchsticks) sum += m;
        if (sum % 4 != 0) return false;
        Arrays.sort(matchsticks);
        int side = sum / 4;
        if (matchsticks[matchsticks.length - 1] > side) return false;
        return dfs(matchsticks, matchsticks.length - 1, new int[4], side);
    }

    private boolean dfs(int[] m, int idx, int[] sides, int target) {
        if (idx < 0) return true;
        for (int i = 0; i < 4; i++) {
            if (sides[i] + m[idx] <= target) {
                sides[i] += m[idx];
                if (dfs(m, idx - 1, sides, target)) return true;
                sides[i] -= m[idx];
            }
            if (sides[i] == 0) break;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0473_MatchsticksToSquare sol = new LC0473_MatchsticksToSquare();
        System.out.println(sol.makesquare(new int[]{1, 1, 2, 2, 2})); // true
    }
}

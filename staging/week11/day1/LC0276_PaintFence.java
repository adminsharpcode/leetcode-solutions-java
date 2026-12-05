/**
 * Problem: 276. Paint Fence
 * Difficulty: Medium
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Linear recurrence tracking ways with last two posts same vs different colors.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0276_PaintFence {
    public int numWays(int n, int k) {
        if (n == 1) return k;
        int same = k, diff = k * (k - 1);
        for (int i = 3; i <= n; i++) {
            int nextSame = diff;
            int nextDiff = (same + diff) * (k - 1);
            same = nextSame; diff = nextDiff;
        }
        return same + diff;
    }

    public static void main(String[] args) {
        LC0276_PaintFence sol = new LC0276_PaintFence();
        System.out.println(sol.numWays(3, 2)); // 6
    }
}

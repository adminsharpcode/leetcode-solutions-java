import java.util.*;

/**
 * Problem: 1552. Magnetic Force Between Two Balls
 * Difficulty: Medium
 * Category: Array, Binary Search, Sorting
 *
 * Algorithm:
 * Sort basket positions; binary search largest minimum pairwise separation supporting m placed balls greedily.
 *
 * Time Complexity: O(N log P)
 * Space Complexity: O(1)
 */
public class LC1552_MagneticForceBetweenTwoBalls {
    public int maxDistance(int[] position, int m) {
        Arrays.sort(position);
        int lo = 1, hi = position[position.length - 1] - position[0], ans = 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (canPlace(position, m, mid)) { ans = mid; lo = mid + 1; }
            else hi = mid - 1;
        }
        return ans;
    }

    private boolean canPlace(int[] pos, int m, int dist) {
        int cnt = 1, last = pos[0];
        for (int i = 1; i < pos.length && cnt < m; i++) {
            if (pos[i] - last >= dist) { cnt++; last = pos[i]; }
        }
        return cnt >= m;
    }

    public static void main(String[] args) {
        LC1552_MagneticForceBetweenTwoBalls sol = new LC1552_MagneticForceBetweenTwoBalls();
        System.out.println(sol.maxDistance(new int[]{1,2,3,4,7}, 3)); // 3
    }
}

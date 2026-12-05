/**
 * Problem: 1326. Minimum Number of Taps to Open to Water a Garden
 * Difficulty: Hard
 * Category: Array, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Convert each tap interval to maxReach[left] jump array and apply greedy Jump Game II sweep across [0..n].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1326_MinTapsToWaterGarden {
    public int minTaps(int n, int[] ranges) {
        int[] reach = new int[n + 1];
        for (int i = 0; i <= n; i++) {
            int l = Math.max(0, i - ranges[i]), r = Math.min(n, i + ranges[i]);
            reach[l] = Math.max(reach[l], r);
        }
        int taps = 0, curEnd = 0, farthest = 0;
        for (int i = 0; i < n; i++) {
            farthest = Math.max(farthest, reach[i]);
            if (i == curEnd) {
                if (farthest <= i) return -1;
                taps++; curEnd = farthest;
            }
        }
        return taps;
    }

    public static void main(String[] args) {
        LC1326_MinTapsToWaterGarden sol = new LC1326_MinTapsToWaterGarden();
        System.out.println(sol.minTaps(5, new int[]{3,4,1,1,0,0})); // 1
    }
}

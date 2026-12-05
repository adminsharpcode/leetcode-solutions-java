/**
 * Problem: 264. Ugly Number II
 * Difficulty: Medium
 * Category: Hash Table, Math, Dynamic Programming, Heap
 *
 * Algorithm:
 * Three-pointer DP generating sorted ugly numbers cleanly via multiples of 2, 3, and 5.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0264_UglyNumberII {

    public int nthUglyNumber(int n) {
        int[] dp = new int[n];
        dp[0] = 1;
        int p2 = 0, p3 = 0, p5 = 0;

        for (int i = 1; i < n; i++) {
            int next2 = dp[p2] * 2, next3 = dp[p3] * 3, next5 = dp[p5] * 5;
            int min = Math.min(next2, Math.min(next3, next5));
            dp[i] = min;
            if (min == next2) p2++;
            if (min == next3) p3++;
            if (min == next5) p5++;
        }
        return dp[n - 1];
    }

    public static void main(String[] args) {
        LC0264_UglyNumberII sol = new LC0264_UglyNumberII();
        System.out.println(sol.nthUglyNumber(10)); // 12
    }
}

/**
 * Problem: 265. Paint House II
 * Difficulty: Hard
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Track only previous row minimum and second minimum color costs to transition k colors in O(N * K).
 *
 * Time Complexity: O(N * K)
 * Space Complexity: O(1)
 */
public class LC0265_PaintHouseII {
    public int minCostII(int[][] costs) {
        int n = costs.length, k = costs[0].length;
        int min1 = 0, min2 = 0, minColor = -1;
        for (int i = 0; i < n; i++) {
            int nMin1 = Integer.MAX_VALUE, nMin2 = Integer.MAX_VALUE, nColor = -1;
            for (int c = 0; c < k; c++) {
                int cost = costs[i][c] + (c == minColor ? min2 : min1);
                if (cost < nMin1) { nMin2 = nMin1; nMin1 = cost; nColor = c; }
                else if (cost < nMin2) nMin2 = cost;
            }
            min1 = nMin1; min2 = nMin2; minColor = nColor;
        }
        return min1;
    }

    public static void main(String[] args) {
        LC0265_PaintHouseII sol = new LC0265_PaintHouseII();
        System.out.println(sol.minCostII(new int[][]{{1,5,3},{2,9,4}})); // 5
    }
}

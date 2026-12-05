/**
 * Problem: 256. Paint House
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Rolling 3-color state DP adding minimum of the other two prior house costs at each step.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0256_PaintHouse {
    public int minCost(int[][] costs) {
        int r = 0, g = 0, b = 0;
        for (int[] c : costs) {
            int nr = c[0] + Math.min(g, b);
            int ng = c[1] + Math.min(r, b);
            int nb = c[2] + Math.min(r, g);
            r = nr; g = ng; b = nb;
        }
        return Math.min(r, Math.min(g, b));
    }

    public static void main(String[] args) {
        LC0256_PaintHouse sol = new LC0256_PaintHouse();
        System.out.println(sol.minCost(new int[][]{{17,2,17},{16,16,5},{14,3,19}})); // 10
    }
}

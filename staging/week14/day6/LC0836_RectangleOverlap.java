/**
 * Problem: 836. Rectangle Overlap
 * Difficulty: Easy
 * Category: Math, Geometry
 *
 * Algorithm:
 * Check strict X and Y interval overlaps Math.min(x2, x4) > Math.max(x1, x3) and same for Y.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0836_RectangleOverlap {
    public boolean isRectangleOverlap(int[] rec1, int[] rec2) {
        return Math.min(rec1[2], rec2[2]) > Math.max(rec1[0], rec2[0]) &&
               Math.min(rec1[3], rec2[3]) > Math.max(rec1[1], rec2[1]);
    }

    public static void main(String[] args) {
        LC0836_RectangleOverlap sol = new LC0836_RectangleOverlap();
        System.out.println(sol.isRectangleOverlap(new int[]{0,0,2,2}, new int[]{1,1,3,3})); // true
    }
}

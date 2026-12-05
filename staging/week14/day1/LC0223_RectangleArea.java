/**
 * Problem: 223. Rectangle Area
 * Difficulty: Medium
 * Category: Math, Geometry
 *
 * Algorithm:
 * Sum individual rectangle areas and subtract positive X-overlap * Y-overlap intersection.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0223_RectangleArea {
    public int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        int a1 = (ax2 - ax1) * (ay2 - ay1);
        int a2 = (bx2 - bx1) * (by2 - by1);
        int ox = Math.max(0, Math.min(ax2, bx2) - Math.max(ax1, bx1));
        int oy = Math.max(0, Math.min(ay2, by2) - Math.max(ay1, by1));
        return a1 + a2 - ox * oy;
    }

    public static void main(String[] args) {
        LC0223_RectangleArea sol = new LC0223_RectangleArea();
        System.out.println(sol.computeArea(-3, 0, 3, 4, 0, -1, 9, 2)); // 45
    }
}

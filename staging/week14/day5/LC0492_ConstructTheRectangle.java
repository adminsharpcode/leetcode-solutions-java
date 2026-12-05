import java.util.*;

/**
 * Problem: 492. Construct the Rectangle
 * Difficulty: Easy
 * Category: Math
 *
 * Algorithm:
 * Search downward from floor(sqrt(area)) for the largest integer width W dividing area evenly.
 *
 * Time Complexity: O(sqrt N)
 * Space Complexity: O(1)
 */
public class LC0492_ConstructTheRectangle {
    public int[] constructRectangle(int area) {
        int w = (int) Math.sqrt(area);
        while (area % w != 0) w--;
        return new int[]{area / w, w};
    }

    public static void main(String[] args) {
        LC0492_ConstructTheRectangle sol = new LC0492_ConstructTheRectangle();
        System.out.println(Arrays.toString(sol.constructRectangle(122122)));
    }
}

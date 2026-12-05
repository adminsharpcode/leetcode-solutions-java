import java.util.*;

/**
 * Problem: 475. Heaters
 * Difficulty: Medium
 * Category: Array, Two Pointers, Binary Search, Sorting
 *
 * Algorithm:
 * Sort houses and heaters; advance heater index until next heater is strictly closer, tracking global max radius.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0475_Heaters {
    public int findRadius(int[] houses, int[] heaters) {
        Arrays.sort(houses);
        Arrays.sort(heaters);
        int i = 0, radius = 0;
        for (int h : houses) {
            while (i + 1 < heaters.length && Math.abs(heaters[i + 1] - h) <= Math.abs(heaters[i] - h)) i++;
            radius = Math.max(radius, Math.abs(heaters[i] - h));
        }
        return radius;
    }

    public static void main(String[] args) {
        LC0475_Heaters sol = new LC0475_Heaters();
        System.out.println(sol.findRadius(new int[]{1,2,3,4}, new int[]{1,4})); // 1
    }
}

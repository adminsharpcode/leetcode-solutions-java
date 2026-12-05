import java.util.*;

/**
 * Problem: 1710. Maximum Units on a Truck
 * Difficulty: Easy
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort box types descending by unitsPerBox and load full capacity greedily.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1710_MaximumUnitsOnATruck {
    public int maximumUnits(int[][] boxTypes, int truckSize) {
        Arrays.sort(boxTypes, (a, b) -> b[1] - a[1]);
        int units = 0;
        for (int[] bt : boxTypes) {
            int take = Math.min(truckSize, bt[0]);
            units += take * bt[1];
            truckSize -= take;
            if (truckSize == 0) break;
        }
        return units;
    }

    public static void main(String[] args) {
        LC1710_MaximumUnitsOnATruck sol = new LC1710_MaximumUnitsOnATruck();
        System.out.println(sol.maximumUnits(new int[][]{{1,3},{2,2},{3,1}}, 4)); // 8
    }
}

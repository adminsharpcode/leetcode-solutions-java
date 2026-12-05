/**
 * Problem: 1094. Car Pooling
 * Difficulty: Medium
 * Category: Array, Sorting, Heap, Simulation, Prefix Sum
 *
 * Algorithm:
 * Difference array across coordinates 0..1000 checking running prefix passenger count never exceeds capacity.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(1)
 */
public class LC1094_CarPooling {
    public boolean carPooling(int[][] trips, int capacity) {
        int[] diff = new int[1001];
        for (int[] t : trips) { diff[t[1]] += t[0]; diff[t[2]] -= t[0]; }
        int load = 0;
        for (int d : diff) {
            load += d;
            if (load > capacity) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC1094_CarPooling sol = new LC1094_CarPooling();
        System.out.println(sol.carPooling(new int[][]{{2,1,5},{3,3,7}}, 4)); // false
    }
}

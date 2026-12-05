import java.util.*;

/**
 * Problem: 1642. Furthest Building You Can Reach
 * Difficulty: Medium
 * Category: Array, Greedy, Heap
 *
 * Algorithm:
 * Allocate ladders to largest climbs lazily via size-ladders min-heap; pay excess climbs from bricks budget.
 *
 * Time Complexity: O(N log L)
 * Space Complexity: O(L)
 */
public class LC1642_FurthestBuildingYouCanReach {
    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        for (int i = 0; i < heights.length - 1; i++) {
            int climb = heights[i + 1] - heights[i];
            if (climb > 0) {
                minHeap.offer(climb);
                if (minHeap.size() > ladders) bricks -= minHeap.poll();
                if (bricks < 0) return i;
            }
        }
        return heights.length - 1;
    }

    public static void main(String[] args) {
        LC1642_FurthestBuildingYouCanReach sol = new LC1642_FurthestBuildingYouCanReach();
        System.out.println(sol.furthestBuilding(new int[]{4,2,7,6,9,14,12}, 5, 1)); // 4
    }
}

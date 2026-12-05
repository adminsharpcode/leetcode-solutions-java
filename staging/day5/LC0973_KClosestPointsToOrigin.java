import java.util.*;

/**
 * Problem: 973. K Closest Points to Origin
 * Difficulty: Medium
 * Category: Array, Math, Divide and Conquer, Geometry, Sorting, Heap
 *
 * Algorithm:
 * Maintain a max-heap of size k ordered by squared Euclidean distance x^2 + y^2.
 *
 * Time Complexity: O(N log K)
 * Space Complexity: O(K)
 */
public class LC0973_KClosestPointsToOrigin {

    public int[][] kClosest(int[][] points, int k) {
        PriorityQueue<int[]> maxHeap = new PriorityQueue<>(
            (a, b) -> (b[0] * b[0] + b[1] * b[1]) - (a[0] * a[0] + a[1] * a[1])
        );
        for (int[] p : points) {
            maxHeap.offer(p);
            if (maxHeap.size() > k) maxHeap.poll();
        }
        return maxHeap.toArray(new int[k][]);
    }

    public static void main(String[] args) {
        LC0973_KClosestPointsToOrigin sol = new LC0973_KClosestPointsToOrigin();
        System.out.println(Arrays.deepToString(sol.kClosest(new int[][]{{1,3},{-2,2}}, 1))); // [[-2, 2]]
    }
}

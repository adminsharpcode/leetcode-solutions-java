import java.util.*;

/**
 * Problem: 1481. Least Number of Unique Integers after K Removals
 * Difficulty: Medium
 * Category: Array, Hash Table, Greedy, Sorting, Counting
 *
 * Algorithm:
 * Sort unique value frequencies ascending and delete smallest groups within budget k.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC1481_LeastUniqueIntsAfterKRemovals {
    public int findLeastNumOfUniqueInts(int[] arr, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : arr) freq.merge(x, 1, Integer::sum);
        List<Integer> counts = new ArrayList<>(freq.values());
        Collections.sort(counts);
        int removed = 0;
        for (int c : counts) {
            if (k >= c) { k -= c; removed++; }
            else break;
        }
        return counts.size() - removed;
    }

    public static void main(String[] args) {
        LC1481_LeastUniqueIntsAfterKRemovals sol = new LC1481_LeastUniqueIntsAfterKRemovals();
        System.out.println(sol.findLeastNumOfUniqueInts(new int[]{4,3,1,1,3,3,2}, 3)); // 2
    }
}

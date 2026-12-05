import java.util.*;

/**
 * Problem: 646. Maximum Length of Pair Chain
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy, Sorting
 *
 * Algorithm:
 * Sort pairs ascending by second element and greedily extend chain whenever start > prevEnd.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0646_MaxLengthOfPairChain {
    public int findLongestChain(int[][] pairs) {
        Arrays.sort(pairs, Comparator.comparingInt(a -> a[1]));
        int curEnd = Integer.MIN_VALUE, count = 0;
        for (int[] p : pairs) {
            if (p[0] > curEnd) { count++; curEnd = p[1]; }
        }
        return count;
    }

    public static void main(String[] args) {
        LC0646_MaxLengthOfPairChain sol = new LC0646_MaxLengthOfPairChain();
        System.out.println(sol.findLongestChain(new int[][]{{1,2},{2,3},{3,4}})); // 2
    }
}

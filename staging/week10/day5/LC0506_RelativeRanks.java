import java.util.*;

/**
 * Problem: 506. Relative Ranks
 * Difficulty: Easy
 * Category: Array, Sorting, Heap
 *
 * Algorithm:
 * Sort athlete indices descending by score and assign medals to top 3 ranks.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0506_RelativeRanks {
    public String[] findRelativeRanks(int[] score) {
        int n = score.length;
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        Arrays.sort(idx, (a, b) -> score[b] - score[a]);
        String[] res = new String[n];
        for (int r = 0; r < n; r++) {
            if (r == 0) res[idx[r]] = "Gold Medal";
            else if (r == 1) res[idx[r]] = "Silver Medal";
            else if (r == 2) res[idx[r]] = "Bronze Medal";
            else res[idx[r]] = String.valueOf(r + 1);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0506_RelativeRanks sol = new LC0506_RelativeRanks();
        System.out.println(Arrays.toString(sol.findRelativeRanks(new int[]{5, 4, 3, 2, 1})));
    }
}

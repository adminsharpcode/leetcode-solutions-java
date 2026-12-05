import java.util.*;

/**
 * Problem: 1235. Maximum Profit in Job Scheduling
 * Difficulty: Hard
 * Category: Array, Binary Search, Dynamic Programming, Sorting
 *
 * Algorithm:
 * Sort jobs ascending by end time and binary search latest non-overlapping job end for Weighted Interval DP.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC1235_MaxProfitInJobScheduling {
    public int jobScheduling(int[] startTime, int[] endTime, int[] profit) {
        int n = startTime.length;
        int[][] jobs = new int[n][3];
        for (int i = 0; i < n; i++) jobs[i] = new int[]{startTime[i], endTime[i], profit[i]};
        Arrays.sort(jobs, Comparator.comparingInt(a -> a[1]));
        TreeMap<Integer, Integer> dp = new TreeMap<>();
        dp.put(0, 0);
        for (int[] job : jobs) {
            int cur = dp.floorEntry(job[0]).getValue() + job[2];
            if (cur > dp.lastEntry().getValue()) dp.put(job[1], cur);
        }
        return dp.lastEntry().getValue();
    }

    public static void main(String[] args) {
        LC1235_MaxProfitInJobScheduling sol = new LC1235_MaxProfitInJobScheduling();
        System.out.println(sol.jobScheduling(new int[]{1,2,3,3}, new int[]{3,4,5,6}, new int[]{50,10,40,70})); // 120
    }
}

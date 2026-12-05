/**
 * Problem: 581. Shortest Unsorted Continuous Subarray
 * Difficulty: Medium
 * Category: Array, Two Pointers, Stack, Greedy, Sorting
 *
 * Algorithm:
 * Sweep left-to-right tracking running max to find rightmost out-of-order index, and right-to-left for leftmost.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0581_ShortestUnsortedSubarray {
    public int findUnsortedSubarray(int[] nums) {
        int n = nums.length, maxSeen = Integer.MIN_VALUE, minSeen = Integer.MAX_VALUE;
        int right = -1, left = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] < maxSeen) right = i;
            else maxSeen = nums[i];
        }
        for (int i = n - 1; i >= 0; i--) {
            if (nums[i] > minSeen) left = i;
            else minSeen = nums[i];
        }
        return right == -1 ? 0 : right - left + 1;
    }

    public static void main(String[] args) {
        LC0581_ShortestUnsortedSubarray sol = new LC0581_ShortestUnsortedSubarray();
        System.out.println(sol.findUnsortedSubarray(new int[]{2,6,4,8,10,9,15})); // 5
    }
}

/**
 * Problem: 1004. Max Consecutive Ones III
 * Difficulty: Medium
 * Category: Array, Binary Search, Sliding Window, Prefix Sum
 *
 * Algorithm:
 * Expand sliding window right; advance left pointer when zero count exceeds budget k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1004_MaxConsecutiveOnesIII {
    public int longestOnes(int[] nums, int k) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < nums.length; right++) {
            if (nums[right] == 0) zeros++;
            while (zeros > k) {
                if (nums[left++] == 0) zeros--;
            }
            best = Math.max(best, right - left + 1);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1004_MaxConsecutiveOnesIII sol = new LC1004_MaxConsecutiveOnesIII();
        System.out.println(sol.longestOnes(new int[]{1,1,1,0,0,0,1,1,1,1,0}, 2)); // 6
    }
}

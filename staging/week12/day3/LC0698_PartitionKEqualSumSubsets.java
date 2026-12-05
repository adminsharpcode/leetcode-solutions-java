import java.util.*;

/**
 * Problem: 698. Partition to K Equal Sum Subsets
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Backtracking, Bitmask
 *
 * Algorithm:
 * Sort descending and assign elements into k equal-target buckets skipping duplicate empty-bucket symmetries.
 *
 * Time Complexity: O(K^N)
 * Space Complexity: O(N)
 */
public class LC0698_PartitionKEqualSumSubsets {
    public boolean canPartitionKSubsets(int[] nums, int k) {
        int sum = 0;
        for (int n : nums) sum += n;
        if (sum % k != 0) return false;
        Arrays.sort(nums);
        int target = sum / k;
        if (nums[nums.length - 1] > target) return false;
        return dfs(nums, nums.length - 1, new int[k], target);
    }

    private boolean dfs(int[] nums, int idx, int[] buckets, int target) {
        if (idx < 0) return true;
        for (int i = 0; i < buckets.length; i++) {
            if (buckets[i] + nums[idx] <= target) {
                buckets[i] += nums[idx];
                if (dfs(nums, idx - 1, buckets, target)) return true;
                buckets[i] -= nums[idx];
            }
            if (buckets[i] == 0) break;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0698_PartitionKEqualSumSubsets sol = new LC0698_PartitionKEqualSumSubsets();
        System.out.println(sol.canPartitionKSubsets(new int[]{4,3,2,3,5,2,1}, 4)); // true
    }
}

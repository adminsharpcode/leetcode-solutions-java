/**
 * Problem: 303. Range Sum Query - Immutable
 * Difficulty: Easy
 * Category: Array, Design, Prefix Sum
 *
 * Algorithm:
 * Precompute 1D prefix sums allowing O(1) subarray sum queries.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0303_RangeSumQueryImmutable {
    private final int[] prefix;

    public LC0303_RangeSumQueryImmutable(int[] nums) {
        prefix = new int[nums.length + 1];
        for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
    }

    public int sumRange(int left, int right) {
        return prefix[right + 1] - prefix[left];
    }

    public static void main(String[] args) {
        LC0303_RangeSumQueryImmutable numArray = new LC0303_RangeSumQueryImmutable(new int[]{-2, 0, 3, -5, 2, -1});
        System.out.println(numArray.sumRange(0, 2)); // 1
        System.out.println(numArray.sumRange(2, 5)); // -1
    }
}

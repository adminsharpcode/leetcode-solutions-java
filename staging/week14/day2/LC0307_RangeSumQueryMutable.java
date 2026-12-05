/**
 * Problem: 307. Range Sum Query - Mutable
 * Difficulty: Medium
 * Category: Array, Design, Binary Indexed Tree, Segment Tree
 *
 * Algorithm:
 * Binary Indexed Tree (Fenwick Tree) supporting O(log N) point updates and O(log N) range sum queries.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(N)
 */
public class LC0307_RangeSumQueryMutable {
    private final int[] bit, nums;

    public LC0307_RangeSumQueryMutable(int[] nums) {
        this.nums = new int[nums.length];
        this.bit = new int[nums.length + 1];
        for (int i = 0; i < nums.length; i++) update(i, nums[i]);
    }

    public void update(int index, int val) {
        int delta = val - nums[index];
        nums[index] = val;
        for (int i = index + 1; i < bit.length; i += i & -i) bit[i] += delta;
    }

    private int prefix(int i) {
        int s = 0;
        for (i++; i > 0; i -= i & -i) s += bit[i];
        return s;
    }

    public int sumRange(int left, int right) {
        return prefix(right) - (left == 0 ? 0 : prefix(left - 1));
    }

    public static void main(String[] args) {
        LC0307_RangeSumQueryMutable numArr = new LC0307_RangeSumQueryMutable(new int[]{1, 3, 5});
        System.out.println(numArr.sumRange(0, 2)); // 9
        numArr.update(1, 2);
        System.out.println(numArr.sumRange(0, 2)); // 8
    }
}

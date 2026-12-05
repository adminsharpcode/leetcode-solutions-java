/**
 * Problem: 287. Find the Duplicate Number
 * Difficulty: Medium
 * Category: Array, Two Pointers, Binary Search, Bit Manipulation
 *
 * Algorithm:
 * Floyd's Tortoise and Hare cycle detection viewing values as next-index pointers.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0287_FindTheDuplicateNumber {
    public int findDuplicate(int[] nums) {
        int slow = nums[0], fast = nums[0];
        do {
            slow = nums[slow];
            fast = nums[nums[fast]];
        } while (slow != fast);
        slow = nums[0];
        while (slow != fast) {
            slow = nums[slow];
            fast = nums[fast];
        }
        return slow;
    }

    public static void main(String[] args) {
        LC0287_FindTheDuplicateNumber sol = new LC0287_FindTheDuplicateNumber();
        System.out.println(sol.findDuplicate(new int[]{1, 3, 4, 2, 2})); // 2
    }
}

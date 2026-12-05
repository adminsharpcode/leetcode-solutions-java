/**
 * Problem: 41. First Missing Positive
 * Difficulty: Hard
 * Category: Array, Hash Table
 *
 * Algorithm:
 * Cyclic sort placing each positive x in [1, n] at index x - 1.
 * First index i with nums[i] != i + 1 reveals the missing integer.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0041_FirstMissingPositive {
    public int firstMissingPositive(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n; i++) {
            while (nums[i] > 0 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {
                int target = nums[i] - 1;
                int tmp = nums[target];
                nums[target] = nums[i];
                nums[i] = tmp;
            }
        }
        for (int i = 0; i < n; i++) {
            if (nums[i] != i + 1) return i + 1;
        }
        return n + 1;
    }

    public static void main(String[] args) {
        LC0041_FirstMissingPositive sol = new LC0041_FirstMissingPositive();
        System.out.println(sol.firstMissingPositive(new int[]{3, 4, -1, 1})); // 2
    }
}

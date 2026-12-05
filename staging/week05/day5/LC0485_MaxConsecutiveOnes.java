/**
 * Problem: 485. Max Consecutive Ones
 * Difficulty: Easy
 * Category: Array
 *
 * Algorithm:
 * Single pass tracking current streak of 1s and updating maximum streak.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0485_MaxConsecutiveOnes {
    public int findMaxConsecutiveOnes(int[] nums) {
        int cur = 0, best = 0;
        for (int x : nums) {
            cur = (x == 1) ? cur + 1 : 0;
            best = Math.max(best, cur);
        }
        return best;
    }

    public static void main(String[] args) {
        LC0485_MaxConsecutiveOnes sol = new LC0485_MaxConsecutiveOnes();
        System.out.println(sol.findMaxConsecutiveOnes(new int[]{1,1,0,1,1,1})); // 3
    }
}

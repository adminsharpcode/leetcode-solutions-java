/**
 * Problem: 334. Increasing Triplet Subsequence
 * Difficulty: Medium
 * Category: Array, Greedy
 *
 * Algorithm:
 * Track smallest first value and smallest second value; any element strictly above second confirms triplet.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0334_IncreasingTripletSubsequence {
    public boolean increasingTriplet(int[] nums) {
        int first = Integer.MAX_VALUE, second = Integer.MAX_VALUE;
        for (int n : nums) {
            if (n <= first) first = n;
            else if (n <= second) second = n;
            else return true;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0334_IncreasingTripletSubsequence sol = new LC0334_IncreasingTripletSubsequence();
        System.out.println(sol.increasingTriplet(new int[]{2, 1, 5, 0, 4, 6})); // true
    }
}

import java.util.*;

/**
 * Problem: 60. Permutation Sequence
 * Difficulty: Hard
 * Category: Math, Recursion
 *
 * Algorithm:
 * Factorial number system picks each digit directly by dividing (k - 1) by (n - 1)!.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0060_PermutationSequence {
    public String getPermutation(int n, int k) {
        List<Integer> nums = new ArrayList<>();
        int fact = 1;
        for (int i = 1; i <= n; i++) {
            nums.add(i);
            fact *= i;
        }
        k--;
        StringBuilder sb = new StringBuilder();
        for (int i = n; i >= 1; i--) {
            fact /= i;
            int idx = k / fact;
            sb.append(nums.remove(idx));
            k %= fact;
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0060_PermutationSequence sol = new LC0060_PermutationSequence();
        System.out.println(sol.getPermutation(3, 3)); // 213
    }
}

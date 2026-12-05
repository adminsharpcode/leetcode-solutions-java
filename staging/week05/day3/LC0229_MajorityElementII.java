import java.util.*;

/**
 * Problem: 229. Majority Element II
 * Difficulty: Medium
 * Category: Array, Hash Table, Counting
 *
 * Algorithm:
 * Generalized Boyer-Moore voting for two candidates appearing strictly more than N/3 times, followed by count verification.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0229_MajorityElementII {
    public List<Integer> majorityElement(int[] nums) {
        int c1 = 0, c2 = 1, v1 = 0, v2 = 0;
        for (int n : nums) {
            if (n == c1) v1++;
            else if (n == c2) v2++;
            else if (v1 == 0) { c1 = n; v1 = 1; }
            else if (v2 == 0) { c2 = n; v2 = 1; }
            else { v1--; v2--; }
        }
        v1 = 0; v2 = 0;
        for (int n : nums) {
            if (n == c1) v1++;
            else if (n == c2) v2++;
        }
        List<Integer> res = new ArrayList<>();
        if (v1 > nums.length / 3) res.add(c1);
        if (v2 > nums.length / 3) res.add(c2);
        return res;
    }

    public static void main(String[] args) {
        LC0229_MajorityElementII sol = new LC0229_MajorityElementII();
        System.out.println(sol.majorityElement(new int[]{3, 2, 3})); // [3]
    }
}

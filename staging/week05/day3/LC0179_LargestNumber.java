import java.util.*;

/**
 * Problem: 179. Largest Number
 * Difficulty: Medium
 * Category: Array, String, Greedy, Sorting
 *
 * Algorithm:
 * Sort stringified numbers using concatenation comparator (b + a).compareTo(a + b).
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0179_LargestNumber {
    public String largestNumber(int[] nums) {
        String[] s = new String[nums.length];
        for (int i = 0; i < nums.length; i++) s[i] = String.valueOf(nums[i]);
        Arrays.sort(s, (a, b) -> (b + a).compareTo(a + b));
        if (s[0].equals("0")) return "0";
        StringBuilder sb = new StringBuilder();
        for (String p : s) sb.append(p);
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0179_LargestNumber sol = new LC0179_LargestNumber();
        System.out.println(sol.largestNumber(new int[]{3, 30, 34, 5, 9})); // 9534330
    }
}

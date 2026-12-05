import java.util.*;

/**
 * Problem: 228. Summary Ranges
 * Difficulty: Easy
 * Category: Array
 *
 * Algorithm:
 * Group contiguous runs where nums[i+1] == nums[i] + 1 and format as single value or "start->end".
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0228_SummaryRanges {
    public List<String> summaryRanges(int[] nums) {
        List<String> res = new ArrayList<>();
        int i = 0;
        while (i < nums.length) {
            int start = nums[i];
            while (i + 1 < nums.length && nums[i + 1] == nums[i] + 1) i++;
            res.add(start == nums[i] ? String.valueOf(start) : start + "->" + nums[i]);
            i++;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0228_SummaryRanges sol = new LC0228_SummaryRanges();
        System.out.println(sol.summaryRanges(new int[]{0, 1, 2, 4, 5, 7}));
    }
}

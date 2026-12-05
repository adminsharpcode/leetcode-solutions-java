import java.util.*;

/**
 * Problem: 673. Number of Longest Increasing Subsequence
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Binary Indexed Tree, Segment Tree
 *
 * Algorithm:
 * Maintain parallel arrays len[i] and cnt[i] summing multiplicity of maximal increasing sequences ending at i.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0673_NumberOfLIS {
    public int findNumberOfLIS(int[] nums) {
        int n = nums.length, maxLen = 1;
        int[] len = new int[n], cnt = new int[n];
        Arrays.fill(len, 1); Arrays.fill(cnt, 1);
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (nums[j] < nums[i]) {
                    if (len[j] + 1 > len[i]) { len[i] = len[j] + 1; cnt[i] = cnt[j]; }
                    else if (len[j] + 1 == len[i]) cnt[i] += cnt[j];
                }
            }
            maxLen = Math.max(maxLen, len[i]);
        }
        int total = 0;
        for (int i = 0; i < n; i++) if (len[i] == maxLen) total += cnt[i];
        return total;
    }

    public static void main(String[] args) {
        LC0673_NumberOfLIS sol = new LC0673_NumberOfLIS();
        System.out.println(sol.findNumberOfLIS(new int[]{1,3,5,4,7})); // 2
    }
}

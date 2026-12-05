/**
 * Problem: 1963. Minimum Number of Swaps to Make the String Balanced
 * Difficulty: Medium
 * Category: Two Pointers, String, Stack, Greedy
 *
 * Algorithm:
 * Track unmatched closing brackets; each optimal swap resolves up to two unmatched pairs: (maxUnmatched + 1) / 2.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1963_MinSwapsBalancedString {
    public int minSwaps(String s) {
        int open = 0, unmatched = 0;
        for (char c : s.toCharArray()) {
            if (c == '[') open++;
            else if (open > 0) open--;
            else unmatched++;
        }
        return (unmatched + 1) / 2;
    }

    public static void main(String[] args) {
        LC1963_MinSwapsBalancedString sol = new LC1963_MinSwapsBalancedString();
        System.out.println(sol.minSwaps("]]][[[")); // 2
    }
}

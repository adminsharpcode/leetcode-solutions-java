/**
 * Problem: 96. Unique Binary Search Trees
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Tree, Binary Search Tree
 *
 * Algorithm:
 * Catalan recurrence dp[i] = sum(dp[j] * dp[i - 1 - j]) over left subtree sizes j.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0096_UniqueBinarySearchTrees {
    public int numTrees(int n) {
        int[] dp = new int[n + 1];
        dp[0] = 1; dp[1] = 1;
        for (int i = 2; i <= n; i++) {
            for (int j = 0; j < i; j++) dp[i] += dp[j] * dp[i - 1 - j];
        }
        return dp[n];
    }

    public static void main(String[] args) {
        LC0096_UniqueBinarySearchTrees sol = new LC0096_UniqueBinarySearchTrees();
        System.out.println(sol.numTrees(3)); // 5
    }
}

/**
 * Problem: 474. Ones and Zeroes
 * Difficulty: Medium
 * Category: Array, String, Dynamic Programming
 *
 * Algorithm:
 * 2D 0/1 Knapsack optimizing subset count under zero budget m and one budget n backward.
 *
 * Time Complexity: O(L * M * N)
 * Space Complexity: O(M * N)
 */
public class LC0474_OnesAndZeroes {
    public int findMaxForm(String[] strs, int m, int n) {
        int[][] dp = new int[m + 1][n + 1];
        for (String s : strs) {
            int z = 0, o = 0;
            for (char c : s.toCharArray()) { if (c == '0') z++; else o++; }
            for (int i = m; i >= z; i--)
                for (int j = n; j >= o; j--)
                    dp[i][j] = Math.max(dp[i][j], dp[i - z][j - o] + 1);
        }
        return dp[m][n];
    }

    public static void main(String[] args) {
        LC0474_OnesAndZeroes sol = new LC0474_OnesAndZeroes();
        System.out.println(sol.findMaxForm(new String[]{"10","0001","111001","1","0"}, 5, 3)); // 4
    }
}

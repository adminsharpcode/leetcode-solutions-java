/**
 * Problem: 1105. Filling Bookcase Shelves
 * Difficulty: Medium
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * 1D DP trying placing suffix of books on the current shelf within shelfWidth while tracking row max height.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1105_FillingBookcaseShelves {
    public int minHeightShelves(int[][] books, int shelfWidth) {
        int n = books.length;
        int[] dp = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            int w = 0, h = 0;
            dp[i] = Integer.MAX_VALUE;
            for (int j = i; j >= 1; j--) {
                w += books[j - 1][0];
                if (w > shelfWidth) break;
                h = Math.max(h, books[j - 1][1]);
                dp[i] = Math.min(dp[i], dp[j - 1] + h);
            }
        }
        return dp[n];
    }

    public static void main(String[] args) {
        LC1105_FillingBookcaseShelves sol = new LC1105_FillingBookcaseShelves();
        System.out.println(sol.minHeightShelves(new int[][]{{1,1},{2,3},{2,3},{1,1}}, 4)); // 4
    }
}

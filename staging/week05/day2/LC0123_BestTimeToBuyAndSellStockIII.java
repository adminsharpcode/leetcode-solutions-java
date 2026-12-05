/**
 * Problem: 123. Best Time to Buy and Sell Stock III
 * Difficulty: Hard
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Four-state rolling DP tracking best balances after buy1, sell1, buy2, and sell2.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0123_BestTimeToBuyAndSellStockIII {
    public int maxProfit(int[] prices) {
        int buy1 = Integer.MIN_VALUE, sell1 = 0;
        int buy2 = Integer.MIN_VALUE, sell2 = 0;
        for (int p : prices) {
            buy1 = Math.max(buy1, -p);
            sell1 = Math.max(sell1, buy1 + p);
            buy2 = Math.max(buy2, sell1 - p);
            sell2 = Math.max(sell2, buy2 + p);
        }
        return sell2;
    }

    public static void main(String[] args) {
        LC0123_BestTimeToBuyAndSellStockIII sol = new LC0123_BestTimeToBuyAndSellStockIII();
        System.out.println(sol.maxProfit(new int[]{3, 3, 5, 0, 0, 3, 1, 4})); // 6
    }
}

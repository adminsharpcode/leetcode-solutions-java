/**
 * Problem: 122. Best Time to Buy and Sell Stock II
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Sum every positive consecutive day-to-day price gain greedily.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0122_BestTimeToBuyAndSellStockII {
    public int maxProfit(int[] prices) {
        int profit = 0;
        for (int i = 1; i < prices.length; i++) {
            if (prices[i] > prices[i - 1]) profit += prices[i] - prices[i - 1];
        }
        return profit;
    }

    public static void main(String[] args) {
        LC0122_BestTimeToBuyAndSellStockII sol = new LC0122_BestTimeToBuyAndSellStockII();
        System.out.println(sol.maxProfit(new int[]{7, 1, 5, 3, 6, 4})); // 7
    }
}

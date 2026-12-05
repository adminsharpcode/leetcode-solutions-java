/**
 * Problem: 714. Best Time to Buy and Sell Stock with Transaction Fee
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Two-state DP (cash, hold) deducting fixed transaction fee on each sale transition.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0714_BestTimeStockWithFee {
    public int maxProfit(int[] prices, int fee) {
        int cash = 0, hold = -prices[0];
        for (int p : prices) {
            cash = Math.max(cash, hold + p - fee);
            hold = Math.max(hold, cash - p);
        }
        return cash;
    }

    public static void main(String[] args) {
        LC0714_BestTimeStockWithFee sol = new LC0714_BestTimeStockWithFee();
        System.out.println(sol.maxProfit(new int[]{1,3,2,8,4,9}, 2)); // 8
    }
}

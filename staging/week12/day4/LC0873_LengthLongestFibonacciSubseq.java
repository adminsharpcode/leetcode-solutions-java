import java.util.*;

/**
 * Problem: 873. Length of Longest Fibonacci Subsequence
 * Difficulty: Medium
 * Category: Array, Hash Table, Dynamic Programming
 *
 * Algorithm:
 * Value-to-index map + 2D DP dp[i][j] extending fibonacci chain (arr[j] - arr[i], arr[i], arr[j]).
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0873_LengthLongestFibonacciSubseq {
    public int lenLongestFibSubseq(int[] arr) {
        int n = arr.length, best = 0;
        Map<Integer, Integer> idx = new HashMap<>();
        for (int i = 0; i < n; i++) idx.put(arr[i], i);
        int[][] dp = new int[n][n];
        for (int j = 0; j < n; j++) {
            for (int i = 0; i < j; i++) {
                int prevVal = arr[j] - arr[i];
                Integer k = idx.get(prevVal);
                if (k != null && k < i) {
                    dp[i][j] = (dp[k][i] == 0 ? 2 : dp[k][i]) + 1;
                    best = Math.max(best, dp[i][j]);
                }
            }
        }
        return best >= 3 ? best : 0;
    }

    public static void main(String[] args) {
        LC0873_LengthLongestFibonacciSubseq sol = new LC0873_LengthLongestFibonacciSubseq();
        System.out.println(sol.lenLongestFibSubseq(new int[]{1,2,3,4,5,6,7,8})); // 5
    }
}

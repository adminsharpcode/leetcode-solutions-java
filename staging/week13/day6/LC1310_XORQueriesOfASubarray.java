import java.util.*;

/**
 * Problem: 1310. XOR Queries of a Subarray
 * Difficulty: Medium
 * Category: Array, Bit Manipulation, Prefix Sum
 *
 * Algorithm:
 * Precompute prefix XOR array so each range query [L, R] resolves in O(1) as prefix[R + 1] ^ prefix[L].
 *
 * Time Complexity: O(N + Q)
 * Space Complexity: O(N)
 */
public class LC1310_XORQueriesOfASubarray {
    public int[] xorQueries(int[] arr, int[][] queries) {
        int[] pref = new int[arr.length + 1];
        for (int i = 0; i < arr.length; i++) pref[i + 1] = pref[i] ^ arr[i];
        int[] res = new int[queries.length];
        for (int i = 0; i < queries.length; i++) res[i] = pref[queries[i][1] + 1] ^ pref[queries[i][0]];
        return res;
    }

    public static void main(String[] args) {
        LC1310_XORQueriesOfASubarray sol = new LC1310_XORQueriesOfASubarray();
        System.out.println(Arrays.toString(sol.xorQueries(new int[]{1,3,4,8}, new int[][]{{0,1},{1,2}}))); // [2, 7]
    }
}

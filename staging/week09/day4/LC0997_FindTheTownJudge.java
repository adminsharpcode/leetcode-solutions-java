/**
 * Problem: 997. Find the Town Judge
 * Difficulty: Easy
 * Category: Array, Hash Table, Graph
 *
 * Algorithm:
 * Compute net trust score (indegree - outdegree); only vertex with score n - 1 qualifies as Town Judge.
 *
 * Time Complexity: O(N + E)
 * Space Complexity: O(N)
 */
public class LC0997_FindTheTownJudge {
    public int findJudge(int n, int[][] trust) {
        int[] score = new int[n + 1];
        for (int[] t : trust) { score[t[0]]--; score[t[1]]++; }
        for (int i = 1; i <= n; i++) if (score[i] == n - 1) return i;
        return -1;
    }

    public static void main(String[] args) {
        LC0997_FindTheTownJudge sol = new LC0997_FindTheTownJudge();
        System.out.println(sol.findJudge(3, new int[][]{{1,3},{2,3}})); // 3
    }
}

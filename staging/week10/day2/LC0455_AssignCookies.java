import java.util.*;

/**
 * Problem: 455. Assign Cookies
 * Difficulty: Easy
 * Category: Array, Two Pointers, Greedy, Sorting
 *
 * Algorithm:
 * Sort greed factors and cookie sizes ascending; match smallest adequate cookie per child greedily.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0455_AssignCookies {
    public int findContentChildren(int[] g, int[] s) {
        Arrays.sort(g);
        Arrays.sort(s);
        int child = 0, cookie = 0;
        while (child < g.length && cookie < s.length) {
            if (s[cookie] >= g[child]) child++;
            cookie++;
        }
        return child;
    }

    public static void main(String[] args) {
        LC0455_AssignCookies sol = new LC0455_AssignCookies();
        System.out.println(sol.findContentChildren(new int[]{1,2,3}, new int[]{1,1})); // 1
    }
}

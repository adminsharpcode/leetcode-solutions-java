import java.util.*;

/**
 * Problem: 1472. Design Browser History
 * Difficulty: Medium
 * Category: Array, Linked List, Stack, Design, Doubly-Linked List
 *
 * Algorithm:
 * Dynamic list with active index cursor and maxBound clearing forward history lazily on visit().
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC1472_DesignBrowserHistory {
    private final List<String> hist = new ArrayList<>();
    private int cur = 0, bound = 0;

    public LC1472_DesignBrowserHistory(String homepage) { hist.add(homepage); }

    public void visit(String url) {
        cur++;
        if (cur < hist.size()) hist.set(cur, url);
        else hist.add(url);
        bound = cur;
    }

    public String back(int steps) {
        cur = Math.max(0, cur - steps);
        return hist.get(cur);
    }

    public String forward(int steps) {
        cur = Math.min(bound, cur + steps);
        return hist.get(cur);
    }

    public static void main(String[] args) {
        LC1472_DesignBrowserHistory bh = new LC1472_DesignBrowserHistory("leetcode.com");
        bh.visit("google.com"); bh.visit("github.com");
        System.out.println(bh.back(1)); // google.com
    }
}

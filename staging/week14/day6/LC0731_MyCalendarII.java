import java.util.*;

/**
 * Problem: 731. My Calendar II
 * Difficulty: Medium
 * Category: Array, Binary Search, Design, Segment Tree, Ordered Set
 *
 * Algorithm:
 * Sweep-line TreeMap delta counting (+1 at start, -1 at end); reject and rollback if active overlaps reach 3.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0731_MyCalendarII {
    private final TreeMap<Integer, Integer> delta = new TreeMap<>();

    public boolean book(int start, int end) {
        delta.merge(start, 1, Integer::sum);
        delta.merge(end, -1, Integer::sum);
        int active = 0;
        for (int v : delta.values()) {
            active += v;
            if (active >= 3) {
                delta.merge(start, -1, Integer::sum);
                delta.merge(end, 1, Integer::sum);
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0731_MyCalendarII cal = new LC0731_MyCalendarII();
        System.out.println(cal.book(10, 20) + "," + cal.book(50, 60) + "," + cal.book(10, 40) + "," + cal.book(5, 15));
    }
}

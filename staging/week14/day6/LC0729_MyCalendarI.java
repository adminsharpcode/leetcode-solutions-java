import java.util.*;

/**
 * Problem: 729. My Calendar I
 * Difficulty: Medium
 * Category: Binary Search, Design, Segment Tree, Ordered Set
 *
 * Algorithm:
 * Maintain non-overlapping events in TreeMap<start, end>; check floor and ceiling neighbors before inserting.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(N)
 */
public class LC0729_MyCalendarI {
    private final TreeMap<Integer, Integer> cal = new TreeMap<>();

    public boolean book(int start, int end) {
        Integer prev = cal.floorKey(start), next = cal.ceilingKey(start);
        if ((prev != null && cal.get(prev) > start) || (next != null && next < end)) return false;
        cal.put(start, end);
        return true;
    }

    public static void main(String[] args) {
        LC0729_MyCalendarI cal = new LC0729_MyCalendarI();
        System.out.println(cal.book(10, 20) + "," + cal.book(15, 25) + "," + cal.book(20, 30)); // true,false,true
    }
}

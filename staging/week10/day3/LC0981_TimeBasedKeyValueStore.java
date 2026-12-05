import java.util.*;

/**
 * Problem: 981. Time Based Key-Value Store
 * Difficulty: Medium
 * Category: Hash Table, String, Binary Search, Design
 *
 * Algorithm:
 * Per-key sorted timestamp array with binary search returning floor value <= timestamp.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(N)
 */
public class LC0981_TimeBasedKeyValueStore {
    private static class Entry { int t; String v; Entry(int ts, String val){t=ts;v=val;} }
    private final Map<String, List<Entry>> map = new HashMap<>();

    public void set(String key, String value, int timestamp) {
        map.computeIfAbsent(key, k -> new ArrayList<>()).add(new Entry(timestamp, value));
    }

    public String get(String key, int timestamp) {
        List<Entry> list = map.get(key);
        if (list == null) return "";
        int lo = 0, hi = list.size() - 1;
        String res = "";
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (list.get(mid).t <= timestamp) { res = list.get(mid).v; lo = mid + 1; }
            else hi = mid - 1;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0981_TimeBasedKeyValueStore tm = new LC0981_TimeBasedKeyValueStore();
        tm.set("foo", "bar", 1);
        System.out.println(tm.get("foo", 3)); // bar
    }
}

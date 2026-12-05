import java.util.*;

/**
 * Problem: 1146. Snapshot Array
 * Difficulty: Medium
 * Category: Array, Hash Table, Binary Search, Design
 *
 * Algorithm:
 * Per-index TreeMap storing snap_id -> value overrides; get queries floorEntry(snap_id) in O(log S).
 *
 * Time Complexity: O(log S)
 * Space Complexity: O(S)
 */
public class LC1146_SnapshotArray {
    private final List<TreeMap<Integer, Integer>> history = new ArrayList<>();
    private int snapId = 0;

    public LC1146_SnapshotArray(int length) {
        for (int i = 0; i < length; i++) {
            TreeMap<Integer, Integer> tm = new TreeMap<>();
            tm.put(0, 0);
            history.add(tm);
        }
    }

    public void set(int index, int val) { history.get(index).put(snapId, val); }
    public int snap() { return snapId++; }
    public int get(int index, int snap_id) { return history.get(index).floorEntry(snap_id).getValue(); }

    public static void main(String[] args) {
        LC1146_SnapshotArray sa = new LC1146_SnapshotArray(3);
        sa.set(0, 5);
        int s = sa.snap();
        sa.set(0, 6);
        System.out.println(sa.get(0, s)); // 5
    }
}

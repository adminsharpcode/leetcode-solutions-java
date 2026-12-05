import java.util.*;

/**
 * Problem: 380. Insert Delete GetRandom O(1)
 * Difficulty: Medium
 * Category: Array, Hash Table, Math, Design, Randomized
 *
 * Algorithm:
 * Dynamic ArrayList paired with value->index HashMap; remove swaps element with tail in O(1).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0380_InsertDeleteGetRandomO1 {
    private final List<Integer> list = new ArrayList<>();
    private final Map<Integer, Integer> idx = new HashMap<>();
    private final Random rand = new Random();

    public boolean insert(int val) {
        if (idx.containsKey(val)) return false;
        idx.put(val, list.size());
        list.add(val);
        return true;
    }

    public boolean remove(int val) {
        Integer pos = idx.remove(val);
        if (pos == null) return false;
        int last = list.remove(list.size() - 1);
        if (pos < list.size()) {
            list.set(pos, last);
            idx.put(last, pos);
        }
        return true;
    }

    public int getRandom() { return list.get(rand.nextInt(list.size())); }

    public static void main(String[] args) {
        LC0380_InsertDeleteGetRandomO1 rs = new LC0380_InsertDeleteGetRandomO1();
        rs.insert(1); rs.insert(2); rs.remove(1);
        System.out.println(rs.getRandom()); // 2
    }
}

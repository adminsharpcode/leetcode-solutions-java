import java.util.*;

/**
 * Problem: 381. Insert Delete GetRandom O(1) - Duplicates allowed
 * Difficulty: Hard
 * Category: Array, Hash Table, Math, Design, Randomized
 *
 * Algorithm:
 * Map each value to a LinkedHashSet of list positions; O(1) removal swaps deleted index with tail index set.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0381_InsertDeleteGetRandomDups {
    private final List<Integer> list = new ArrayList<>();
    private final Map<Integer, Set<Integer>> locs = new HashMap<>();
    private final Random rand = new Random();

    public boolean insert(int val) {
        locs.computeIfAbsent(val, k -> new LinkedHashSet<>()).add(list.size());
        list.add(val);
        return locs.get(val).size() == 1;
    }

    public boolean remove(int val) {
        Set<Integer> set = locs.get(val);
        if (set == null || set.isEmpty()) return false;
        int removeIdx = set.iterator().next();
        set.remove(removeIdx);
        int lastIdx = list.size() - 1, lastVal = list.get(lastIdx);
        if (removeIdx < lastIdx) {
            list.set(removeIdx, lastVal);
            locs.get(lastVal).remove(lastIdx);
            locs.get(lastVal).add(removeIdx);
        }
        list.remove(lastIdx);
        return true;
    }

    public int getRandom() { return list.get(rand.nextInt(list.size())); }

    public static void main(String[] args) {
        LC0381_InsertDeleteGetRandomDups col = new LC0381_InsertDeleteGetRandomDups();
        System.out.println(col.insert(1) + "," + col.insert(1) + "," + col.remove(1));
    }
}

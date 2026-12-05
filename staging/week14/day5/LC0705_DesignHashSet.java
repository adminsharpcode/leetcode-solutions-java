import java.util.*;

/**
 * Problem: 705. Design HashSet
 * Difficulty: Easy
 * Category: Array, Hash Table, Linked List, Design, Hash Function
 *
 * Algorithm:
 * Separate chaining HashSet over 1009 prime buckets storing keys in LinkedLists.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0705_DesignHashSet {
    private static final int CAP = 1009;
    private final List<List<Integer>> buckets = new ArrayList<>();

    public LC0705_DesignHashSet() {
        for (int i = 0; i < CAP; i++) buckets.add(new LinkedList<>());
    }

    public void add(int key) {
        List<Integer> b = buckets.get(key % CAP);
        if (!b.contains(key)) b.add(key);
    }

    public void remove(int key) {
        buckets.get(key % CAP).remove(Integer.valueOf(key));
    }

    public boolean contains(int key) {
        return buckets.get(key % CAP).contains(key);
    }

    public static void main(String[] args) {
        LC0705_DesignHashSet set = new LC0705_DesignHashSet();
        set.add(1); set.add(2); set.remove(2);
        System.out.println(set.contains(1) + "," + set.contains(2)); // true,false
    }
}

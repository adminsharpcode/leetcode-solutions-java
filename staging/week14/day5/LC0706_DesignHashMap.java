import java.util.*;

/**
 * Problem: 706. Design HashMap
 * Difficulty: Easy
 * Category: Array, Hash Table, Linked List, Design, Hash Function
 *
 * Algorithm:
 * Separate chaining HashMap using prime bucket array supporting O(1) expected put/get/remove.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0706_DesignHashMap {
    private static class Pair { int k, v; Pair(int k, int v){this.k=k;this.v=v;} }
    private static final int CAP = 1009;
    private final List<List<Pair>> buckets = new ArrayList<>();

    public LC0706_DesignHashMap() {
        for (int i = 0; i < CAP; i++) buckets.add(new LinkedList<>());
    }

    public void put(int key, int value) {
        List<Pair> b = buckets.get(key % CAP);
        for (Pair p : b) if (p.k == key) { p.v = value; return; }
        b.add(new Pair(key, value));
    }

    public int get(int key) {
        for (Pair p : buckets.get(key % CAP)) if (p.k == key) return p.v;
        return -1;
    }

    public void remove(int key) {
        buckets.get(key % CAP).removeIf(p -> p.k == key);
    }

    public static void main(String[] args) {
        LC0706_DesignHashMap map = new LC0706_DesignHashMap();
        map.put(1, 10);
        System.out.println(map.get(1)); // 10
    }
}

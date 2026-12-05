import java.util.*;

/**
 * Problem: 460. LFU Cache
 * Difficulty: Hard
 * Category: Hash Table, Linked List, Design, Doubly-Linked List
 *
 * Algorithm:
 * Combine key->value, key->freq, and freq->LinkedHashSet buckets to evict least frequently used keys in O(1).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(C)
 */
public class LC0460_LFUCache {
    private final int cap;
    private int minFreq = 0;
    private final Map<Integer, Integer> vals = new HashMap<>();
    private final Map<Integer, Integer> freqs = new HashMap<>();
    private final Map<Integer, LinkedHashSet<Integer>> buckets = new HashMap<>();

    public LC0460_LFUCache(int capacity) { this.cap = capacity; }

    public int get(int key) {
        if (!vals.containsKey(key)) return -1;
        bump(key);
        return vals.get(key);
    }

    public void put(int key, int value) {
        if (cap <= 0) return;
        if (vals.containsKey(key)) { vals.put(key, value); bump(key); return; }
        if (vals.size() == cap) {
            LinkedHashSet<Integer> minSet = buckets.get(minFreq);
            int evict = minSet.iterator().next();
            minSet.remove(evict); vals.remove(evict); freqs.remove(evict);
        }
        vals.put(key, value); freqs.put(key, 1); minFreq = 1;
        buckets.computeIfAbsent(1, k -> new LinkedHashSet<>()).add(key);
    }

    private void bump(int key) {
        int f = freqs.get(key);
        freqs.put(key, f + 1);
        buckets.get(f).remove(key);
        if (f == minFreq && buckets.get(f).isEmpty()) minFreq++;
        buckets.computeIfAbsent(f + 1, k -> new LinkedHashSet<>()).add(key);
    }

    public static void main(String[] args) {
        LC0460_LFUCache lfu = new LC0460_LFUCache(2);
        lfu.put(1, 1); lfu.put(2, 2);
        System.out.println(lfu.get(1)); // 1
        lfu.put(3, 3);
        System.out.println(lfu.get(2)); // -1
    }
}

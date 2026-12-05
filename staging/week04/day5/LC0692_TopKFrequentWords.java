import java.util.*;

/**
 * Problem: 692. Top K Frequent Words
 * Difficulty: Medium
 * Category: Hash Table, String, Sorting, Heap, Trie
 *
 * Algorithm:
 * Count frequencies with HashMap, maintain size-k min-heap keeping highest frequency and earliest lexicographical order.
 *
 * Time Complexity: O(N log K)
 * Space Complexity: O(N)
 */
public class LC0692_TopKFrequentWords {

    public List<String> topKFrequent(String[] words, int k) {
        Map<String, Integer> freq = new HashMap<>();
        for (String w : words) freq.merge(w, 1, Integer::sum);

        PriorityQueue<String> pq = new PriorityQueue<>((a, b) -> {
            int cmp = freq.get(a) - freq.get(b);
            return cmp != 0 ? cmp : b.compareTo(a);
        });

        for (String w : freq.keySet()) {
            pq.offer(w);
            if (pq.size() > k) pq.poll();
        }

        LinkedList<String> res = new LinkedList<>();
        while (!pq.isEmpty()) res.addFirst(pq.poll());
        return res;
    }

    public static void main(String[] args) {
        LC0692_TopKFrequentWords sol = new LC0692_TopKFrequentWords();
        System.out.println(sol.topKFrequent(new String[]{"i","love","leetcode","i","love","coding"}, 2));
    }
}

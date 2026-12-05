import java.util.*;

/**
 * Problem: 703. Kth Largest Element in a Stream
 * Difficulty: Easy
 * Category: Tree, Design, Binary Search Tree, Heap, Data Stream
 *
 * Algorithm:
 * Maintain a min-heap bounded to size k; the root always equals the kth largest stream element.
 *
 * Time Complexity: O(log K)
 * Space Complexity: O(K)
 */
public class LC0703_KthLargestElementInStream {

    private final int k;
    private final PriorityQueue<Integer> pq = new PriorityQueue<>();

    public LC0703_KthLargestElementInStream(int k, int[] nums) {
        this.k = k;
        for (int n : nums) add(n);
    }

    public int add(int val) {
        pq.offer(val);
        if (pq.size() > k) pq.poll();
        return pq.peek();
    }

    public static void main(String[] args) {
        LC0703_KthLargestElementInStream kth = new LC0703_KthLargestElementInStream(3, new int[]{4, 5, 8, 2});
        System.out.println(kth.add(3)); // 4
        System.out.println(kth.add(5)); // 5
    }
}

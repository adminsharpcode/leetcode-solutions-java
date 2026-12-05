/**
 * Problem: 622. Design Circular Queue
 * Difficulty: Medium
 * Category: Array, Linked List, Design, Queue
 *
 * Algorithm:
 * Fixed-capacity ring buffer tracking head index and current element count.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(K)
 */
public class LC0622_DesignCircularQueue {
    private final int[] buf;
    private int head = 0, count = 0;

    public LC0622_DesignCircularQueue(int k) { buf = new int[k]; }

    public boolean enQueue(int value) {
        if (isFull()) return false;
        buf[(head + count) % buf.length] = value;
        count++;
        return true;
    }

    public boolean deQueue() {
        if (isEmpty()) return false;
        head = (head + 1) % buf.length;
        count--;
        return true;
    }

    public int Front() { return isEmpty() ? -1 : buf[head]; }
    public int Rear() { return isEmpty() ? -1 : buf[(head + count - 1) % buf.length]; }
    public boolean isEmpty() { return count == 0; }
    public boolean isFull() { return count == buf.length; }

    public static void main(String[] args) {
        LC0622_DesignCircularQueue q = new LC0622_DesignCircularQueue(3);
        q.enQueue(1); q.enQueue(2);
        System.out.println(q.Rear()); // 2
    }
}

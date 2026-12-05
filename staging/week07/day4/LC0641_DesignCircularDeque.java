/**
 * Problem: 641. Design Circular Deque
 * Difficulty: Medium
 * Category: Array, Linked List, Design, Queue
 *
 * Algorithm:
 * Modular front and rear index ring buffer with explicit capacity tracking.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(K)
 */
public class LC0641_DesignCircularDeque {
    private final int[] buf;
    private int head = 0, count = 0;

    public LC0641_DesignCircularDeque(int k) { buf = new int[k]; }

    public boolean insertFront(int value) {
        if (isFull()) return false;
        head = (head - 1 + buf.length) % buf.length;
        buf[head] = value; count++; return true;
    }

    public boolean insertLast(int value) {
        if (isFull()) return false;
        buf[(head + count) % buf.length] = value; count++; return true;
    }

    public boolean deleteFront() {
        if (isEmpty()) return false;
        head = (head + 1) % buf.length; count--; return true;
    }

    public boolean deleteLast() {
        if (isEmpty()) return false;
        count--; return true;
    }

    public int getFront() { return isEmpty() ? -1 : buf[head]; }
    public int getRear() { return isEmpty() ? -1 : buf[(head + count - 1) % buf.length]; }
    public boolean isEmpty() { return count == 0; }
    public boolean isFull() { return count == buf.length; }

    public static void main(String[] args) {
        LC0641_DesignCircularDeque dq = new LC0641_DesignCircularDeque(3);
        dq.insertLast(1); dq.insertFront(2);
        System.out.println(dq.getFront()); // 2
    }
}

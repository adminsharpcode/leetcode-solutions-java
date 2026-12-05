import java.util.*;

/**
 * Problem: 346. Moving Average from Data Stream
 * Difficulty: Easy
 * Category: Array, Design, Queue, Data Stream
 *
 * Algorithm:
 * Circular ring queue maintaining rolling window sum in strict O(1) per next() update.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0346_MovingAverageDataStream {
    private final int[] win;
    private int head = 0, count = 0;
    private double sum = 0;

    public LC0346_MovingAverageDataStream(int size) { win = new int[size]; }

    public double next(int val) {
        if (count == win.length) sum -= win[head];
        else count++;
        win[head] = val;
        sum += val;
        head = (head + 1) % win.length;
        return sum / count;
    }

    public static void main(String[] args) {
        LC0346_MovingAverageDataStream m = new LC0346_MovingAverageDataStream(3);
        System.out.println(m.next(1) + "," + m.next(10) + "," + m.next(3) + "," + m.next(5));
    }
}

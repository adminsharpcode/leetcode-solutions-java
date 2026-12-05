import java.util.*;

/**
 * Problem: 901. Online Stock Span
 * Difficulty: Medium
 * Category: Stack, Design, Monotonic Stack, Data Stream
 *
 * Algorithm:
 * Monotonic decreasing stack merging popped price pairs [price, span] directly into current span.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0901_OnlineStockSpan {
    private final Deque<int[]> st = new ArrayDeque<>();

    public int next(int price) {
        int span = 1;
        while (!st.isEmpty() && st.peek()[0] <= price) span += st.pop()[1];
        st.push(new int[]{price, span});
        return span;
    }

    public static void main(String[] args) {
        LC0901_OnlineStockSpan sp = new LC0901_OnlineStockSpan();
        System.out.println(sp.next(100) + "," + sp.next(80) + "," + sp.next(70) + "," + sp.next(75));
    }
}

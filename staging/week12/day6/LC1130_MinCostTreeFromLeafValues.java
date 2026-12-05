import java.util.*;

/**
 * Problem: 1130. Minimum Cost Tree From Leaf Values
 * Difficulty: Medium
 * Category: Dynamic Programming, Stack, Greedy, Monotonic Stack
 *
 * Algorithm:
 * Monotonic decreasing stack eliminates local valleys by multiplying each valley with its smaller neighbor.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1130_MinCostTreeFromLeafValues {
    public int mctFromLeafValues(int[] arr) {
        Deque<Integer> st = new ArrayDeque<>();
        st.push(Integer.MAX_VALUE);
        int cost = 0;
        for (int v : arr) {
            while (st.peek() <= v) {
                int mid = st.pop();
                cost += mid * Math.min(st.peek(), v);
            }
            st.push(v);
        }
        while (st.size() > 2) cost += st.pop() * st.peek();
        return cost;
    }

    public static void main(String[] args) {
        LC1130_MinCostTreeFromLeafValues sol = new LC1130_MinCostTreeFromLeafValues();
        System.out.println(sol.mctFromLeafValues(new int[]{6, 2, 4})); // 32
    }
}

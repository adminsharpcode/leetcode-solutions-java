import java.util.*;

/**
 * Problem: 946. Validate Stack Sequences
 * Difficulty: Medium
 * Category: Array, Stack, Simulation
 *
 * Algorithm:
 * Simulate pushes sequentially, popping whenever stack top equals next target element in popped.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0946_ValidateStackSequences {
    public boolean validateStackSequences(int[] pushed, int[] popped) {
        Deque<Integer> st = new ArrayDeque<>();
        int j = 0;
        for (int x : pushed) {
            st.push(x);
            while (!st.isEmpty() && st.peek() == popped[j]) { st.pop(); j++; }
        }
        return st.isEmpty();
    }

    public static void main(String[] args) {
        LC0946_ValidateStackSequences sol = new LC0946_ValidateStackSequences();
        System.out.println(sol.validateStackSequences(new int[]{1,2,3,4,5}, new int[]{4,5,3,2,1})); // true
    }
}

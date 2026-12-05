/**
 * Problem: 1381. Design a Stack With Increment Operation
 * Difficulty: Medium
 * Category: Array, Stack, Design
 *
 * Algorithm:
 * Lazy prefix-increment propagation array gives O(1) push, O(1) pop, and O(1) increment.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC1381_StackWithIncrementOperation {
    private final int[] stack, inc;
    private int top = -1;

    public LC1381_StackWithIncrementOperation(int maxSize) {
        stack = new int[maxSize]; inc = new int[maxSize];
    }

    public void push(int x) {
        if (top + 1 < stack.length) stack[++top] = x;
    }

    public int pop() {
        if (top < 0) return -1;
        int val = stack[top] + inc[top];
        if (top > 0) inc[top - 1] += inc[top];
        inc[top--] = 0;
        return val;
    }

    public void increment(int k, int val) {
        int idx = Math.min(k - 1, top);
        if (idx >= 0) inc[idx] += val;
    }

    public static void main(String[] args) {
        LC1381_StackWithIncrementOperation cs = new LC1381_StackWithIncrementOperation(3);
        cs.push(1); cs.push(2); cs.increment(2, 100);
        System.out.println(cs.pop()); // 102
    }
}

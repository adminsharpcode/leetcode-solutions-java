import java.util.*;

/**
 * Problem: 341. Flatten Nested List Iterator
 * Difficulty: Medium
 * Category: Stack, Tree, Depth-First Search, Design, Queue
 *
 * Algorithm:
 * Explicit stack unpacking NestedInteger lists lazily on hasNext() until an integer sits on top.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(D)
 */
public class LC0341_FlattenNestedListIterator implements Iterator<Integer> {
    public interface NestedInteger {
        boolean isInteger();
        Integer getInteger();
        List<NestedInteger> getList();
    }

    private final Deque<NestedInteger> st = new ArrayDeque<>();

    public LC0341_FlattenNestedListIterator(List<NestedInteger> nestedList) {
        for (int i = nestedList.size() - 1; i >= 0; i--) st.push(nestedList.get(i));
    }

    @Override
    public Integer next() { return st.pop().getInteger(); }

    @Override
    public boolean hasNext() {
        while (!st.isEmpty()) {
            NestedInteger top = st.peek();
            if (top.isInteger()) return true;
            st.pop();
            List<NestedInteger> sub = top.getList();
            for (int i = sub.size() - 1; i >= 0; i--) st.push(sub.get(i));
        }
        return false;
    }

    public static void main(String[] args) {
        LC0341_FlattenNestedListIterator it = new LC0341_FlattenNestedListIterator(Collections.emptyList());
        System.out.println(it.hasNext()); // false
    }
}

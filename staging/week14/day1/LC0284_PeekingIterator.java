import java.util.*;

/**
 * Problem: 284. Peeking Iterator
 * Difficulty: Medium
 * Category: Array, Design, Iterator
 *
 * Algorithm:
 * Cache one-step lookahead element eagerly from underlying Iterator<Integer>.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0284_PeekingIterator implements Iterator<Integer> {
    private final Iterator<Integer> it;
    private Integer nextVal;

    public LC0284_PeekingIterator(Iterator<Integer> iterator) {
        this.it = iterator;
        this.nextVal = it.hasNext() ? it.next() : null;
    }

    public Integer peek() { return nextVal; }

    @Override
    public Integer next() {
        Integer cur = nextVal;
        nextVal = it.hasNext() ? it.next() : null;
        return cur;
    }

    @Override
    public boolean hasNext() { return nextVal != null; }

    public static void main(String[] args) {
        LC0284_PeekingIterator pi = new LC0284_PeekingIterator(Arrays.asList(1, 2, 3).iterator());
        System.out.println(pi.next() + "," + pi.peek() + "," + pi.next()); // 1,2,2
    }
}

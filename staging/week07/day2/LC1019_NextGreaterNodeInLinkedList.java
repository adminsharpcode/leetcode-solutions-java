import java.util.*;

/**
 * Problem: 1019. Next Greater Node In Linked List
 * Difficulty: Medium
 * Category: Array, Linked List, Stack, Monotonic Stack
 *
 * Algorithm:
 * Materialize node values into list and resolve next larger element per index via monotonic decreasing stack.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1019_NextGreaterNodeInLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public int[] nextLargerNodes(ListNode head) {
        List<Integer> vals = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) vals.add(c.val);
        int[] res = new int[vals.size()];
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < vals.size(); i++) {
            while (!st.isEmpty() && vals.get(st.peek()) < vals.get(i)) res[st.pop()] = vals.get(i);
            st.push(i);
        }
        return res;
    }

    public static void main(String[] args) {
        LC1019_NextGreaterNodeInLinkedList sol = new LC1019_NextGreaterNodeInLinkedList();
        ListNode a = new ListNode(2); a.next = new ListNode(1); a.next.next = new ListNode(5);
        System.out.println(Arrays.toString(sol.nextLargerNodes(a))); // [5, 5, 0]
    }
}

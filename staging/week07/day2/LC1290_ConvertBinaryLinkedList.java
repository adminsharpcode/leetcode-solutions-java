/**
 * Problem: 1290. Convert Binary Number in a Linked List to Integer
 * Difficulty: Easy
 * Category: Linked List, Math
 *
 * Algorithm:
 * Shift accumulator left by 1 bit and OR node.val across each node.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1290_ConvertBinaryLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public int getDecimalValue(ListNode head) {
        int val = 0;
        for (ListNode c = head; c != null; c = c.next) val = (val << 1) | c.val;
        return val;
    }

    public static void main(String[] args) {
        LC1290_ConvertBinaryLinkedList sol = new LC1290_ConvertBinaryLinkedList();
        ListNode a = new ListNode(1); a.next = new ListNode(0); a.next.next = new ListNode(1);
        System.out.println(sol.getDecimalValue(a)); // 5
    }
}

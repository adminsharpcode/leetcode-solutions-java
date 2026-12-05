/**
 * Problem: 1721. Swapping Nodes in a Linked List
 * Difficulty: Medium
 * Category: Linked List, Two Pointers
 *
 * Algorithm:
 * Advance front pointer k-1 steps, then walk right and second pointers simultaneously until right hits tail.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1721_SwappingNodesInLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode swapNodes(ListNode head, int k) {
        ListNode first = head, right = head, second = head;
        for (int i = 1; i < k; i++) { first = first.next; right = right.next; }
        while (right.next != null) { right = right.next; second = second.next; }
        int tmp = first.val; first.val = second.val; second.val = tmp;
        return head;
    }

    public static void main(String[] args) {
        LC1721_SwappingNodesInLinkedList sol = new LC1721_SwappingNodesInLinkedList();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.swapNodes(a, 1).val); // 3
    }
}

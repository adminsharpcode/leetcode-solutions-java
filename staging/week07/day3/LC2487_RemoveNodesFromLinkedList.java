/**
 * Problem: 2487. Remove Nodes From Linked List
 * Difficulty: Medium
 * Category: Linked List, Stack, Recursion, Monotonic Stack
 *
 * Algorithm:
 * Reverse list, filter nodes strictly below running suffix maximum in one pass, then reverse back.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC2487_RemoveNodesFromLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode removeNodes(ListNode head) {
        head = reverse(head);
        int maxVal = head.val;
        ListNode cur = head;
        while (cur.next != null) {
            if (cur.next.val < maxVal) cur.next = cur.next.next;
            else { cur = cur.next; maxVal = cur.val; }
        }
        return reverse(head);
    }

    private ListNode reverse(ListNode h) {
        ListNode prev = null;
        while (h != null) { ListNode n = h.next; h.next = prev; prev = h; h = n; }
        return prev;
    }

    public static void main(String[] args) {
        LC2487_RemoveNodesFromLinkedList sol = new LC2487_RemoveNodesFromLinkedList();
        ListNode a = new ListNode(5); a.next = new ListNode(2); a.next.next = new ListNode(13);
        System.out.println(sol.removeNodes(a).val); // 13
    }
}

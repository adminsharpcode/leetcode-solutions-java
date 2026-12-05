/**
 * Problem: 2095. Delete the Middle Node of a Linked List
 * Difficulty: Medium
 * Category: Linked List, Two Pointers
 *
 * Algorithm:
 * Advance fast pointer by 2 extra steps initially so slow stops strictly before the middle node.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC2095_DeleteMiddleNode {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode deleteMiddle(ListNode head) {
        if (head == null || head.next == null) return null;
        ListNode slow = head, fast = head.next.next;
        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }
        slow.next = slow.next.next;
        return head;
    }

    public static void main(String[] args) {
        LC2095_DeleteMiddleNode sol = new LC2095_DeleteMiddleNode();
        ListNode a = new ListNode(1); a.next = new ListNode(3); a.next.next = new ListNode(4);
        System.out.println(sol.deleteMiddle(a).next.val); // 4
    }
}

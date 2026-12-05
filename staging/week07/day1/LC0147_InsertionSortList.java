/**
 * Problem: 147. Insertion Sort List
 * Difficulty: Medium
 * Category: Linked List, Sorting
 *
 * Algorithm:
 * Traverse original list inserting each node into its sorted position anchored at dummy head.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC0147_InsertionSortList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode insertionSortList(ListNode head) {
        ListNode dummy = new ListNode(0), cur = head;
        while (cur != null) {
            ListNode next = cur.next, prev = dummy;
            while (prev.next != null && prev.next.val < cur.val) prev = prev.next;
            cur.next = prev.next;
            prev.next = cur;
            cur = next;
        }
        return dummy.next;
    }

    public static void main(String[] args) {
        LC0147_InsertionSortList sol = new LC0147_InsertionSortList();
        ListNode a = new ListNode(4); a.next = new ListNode(2); a.next.next = new ListNode(1);
        System.out.println(sol.insertionSortList(a).val); // 1
    }
}

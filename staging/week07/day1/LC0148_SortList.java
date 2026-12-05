/**
 * Problem: 148. Sort List
 * Difficulty: Medium
 * Category: Linked List, Two Pointers, Divide and Conquer, Sorting, Merge Sort
 *
 * Algorithm:
 * Split list at midpoint via slow/fast pointers, sort halves recursively, and merge sorted lists.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(log N)
 */
public class LC0148_SortList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode sortList(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode slow = head, fast = head.next;
        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }
        ListNode mid = slow.next; slow.next = null;
        return merge(sortList(head), sortList(mid));
    }

    private ListNode merge(ListNode a, ListNode b) {
        ListNode d = new ListNode(0), tail = d;
        while (a != null && b != null) {
            if (a.val <= b.val) { tail.next = a; a = a.next; }
            else { tail.next = b; b = b.next; }
            tail = tail.next;
        }
        tail.next = (a != null) ? a : b;
        return d.next;
    }

    public static void main(String[] args) {
        LC0148_SortList sol = new LC0148_SortList();
        ListNode a = new ListNode(4); a.next = new ListNode(1); a.next.next = new ListNode(3);
        System.out.println(sol.sortList(a).val); // 1
    }
}

/**
 * Problem: 876. Middle of the Linked List
 * Difficulty: Easy
 * Category: Linked List, Two Pointers
 *
 * Algorithm:
 * Fast/slow pointers advancing fast twice per slow step; slow stops at second middle on even lengths.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0876_MiddleOfTheLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode middleNode(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }
        return slow;
    }

    public static void main(String[] args) {
        LC0876_MiddleOfTheLinkedList sol = new LC0876_MiddleOfTheLinkedList();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.middleNode(a).val); // 2
    }
}

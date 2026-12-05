/**
 * Problem: 328. Odd Even Linked List
 * Difficulty: Medium
 * Category: Linked List
 *
 * Algorithm:
 * Maintain odd and even tail pointers rewiring alternating links in O(1) space, then append evenHead to odd tail.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0328_OddEvenLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode oddEvenList(ListNode head) {
        if (head == null) return null;
        ListNode odd = head, even = head.next, evenHead = even;
        while (even != null && even.next != null) {
            odd.next = even.next; odd = odd.next;
            even.next = odd.next; even = even.next;
        }
        odd.next = evenHead;
        return head;
    }

    public static void main(String[] args) {
        LC0328_OddEvenLinkedList sol = new LC0328_OddEvenLinkedList();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.oddEvenList(a).next.val); // 3
    }
}

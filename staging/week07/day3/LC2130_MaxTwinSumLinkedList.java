/**
 * Problem: 2130. Maximum Twin Sum of a Linked List
 * Difficulty: Medium
 * Category: Linked List, Two Pointers, Stack
 *
 * Algorithm:
 * Find middle via slow/fast, reverse second half in-place, and scan mirrored pairs simultaneously.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC2130_MaxTwinSumLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public int pairSum(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }
        ListNode prev = null, cur = slow;
        while (cur != null) { ListNode next = cur.next; cur.next = prev; prev = cur; cur = next; }
        int best = 0;
        while (prev != null) {
            best = Math.max(best, head.val + prev.val);
            head = head.next; prev = prev.next;
        }
        return best;
    }

    public static void main(String[] args) {
        LC2130_MaxTwinSumLinkedList sol = new LC2130_MaxTwinSumLinkedList();
        ListNode a = new ListNode(5); a.next = new ListNode(4); a.next.next = new ListNode(2); a.next.next.next = new ListNode(1);
        System.out.println(sol.pairSum(a)); // 6
    }
}

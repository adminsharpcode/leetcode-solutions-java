import java.util.*;

/**
 * Problem: 445. Add Two Numbers II
 * Difficulty: Medium
 * Category: Linked List, Math, Stack
 *
 * Algorithm:
 * Push digits of both lists onto stacks to add from least significant digit backward without mutating input lists.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC0445_AddTwoNumbersII {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        Deque<Integer> s1 = new ArrayDeque<>(), s2 = new ArrayDeque<>();
        while (l1 != null) { s1.push(l1.val); l1 = l1.next; }
        while (l2 != null) { s2.push(l2.val); l2 = l2.next; }
        ListNode head = null; int carry = 0;
        while (!s1.isEmpty() || !s2.isEmpty() || carry > 0) {
            int sum = carry + (s1.isEmpty() ? 0 : s1.pop()) + (s2.isEmpty() ? 0 : s2.pop());
            ListNode node = new ListNode(sum % 10);
            node.next = head; head = node;
            carry = sum / 10;
        }
        return head;
    }

    public static void main(String[] args) {
        LC0445_AddTwoNumbersII sol = new LC0445_AddTwoNumbersII();
        ListNode a = new ListNode(7); a.next = new ListNode(2);
        ListNode b = new ListNode(8);
        System.out.println(sol.addTwoNumbers(a, b).val); // 8 (80)
    }
}

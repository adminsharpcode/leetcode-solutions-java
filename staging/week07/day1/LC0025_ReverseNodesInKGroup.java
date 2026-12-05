/**
 * Problem: 25. Reverse Nodes in k-Group
 * Difficulty: Hard
 * Category: Linked List, Recursion
 *
 * Algorithm:
 * Count k nodes ahead; if sufficient, reverse k nodes iteratively and reconnect tail to recursive next group.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0025_ReverseNodesInKGroup {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode reverseKGroup(ListNode head, int k) {
        ListNode dummy = new ListNode(0); dummy.next = head;
        ListNode prevGroup = dummy;
        while (true) {
            ListNode kth = prevGroup;
            for (int i = 0; i < k && kth != null; i++) kth = kth.next;
            if (kth == null) break;
            ListNode groupNext = kth.next, prev = groupNext, cur = prevGroup.next;
            while (cur != groupNext) {
                ListNode tmp = cur.next;
                cur.next = prev;
                prev = cur;
                cur = tmp;
            }
            ListNode oldHead = prevGroup.next;
            prevGroup.next = kth;
            prevGroup = oldHead;
        }
        return dummy.next;
    }

    public static void main(String[] args) {
        LC0025_ReverseNodesInKGroup sol = new LC0025_ReverseNodesInKGroup();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.reverseKGroup(a, 2).val); // 2
    }
}

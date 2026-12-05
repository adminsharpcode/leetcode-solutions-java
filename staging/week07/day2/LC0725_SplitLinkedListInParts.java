/**
 * Problem: 725. Split Linked List in Parts
 * Difficulty: Medium
 * Category: Linked List
 *
 * Algorithm:
 * Compute total length N; first N % k parts receive width N / k + 1 and remainder receive N / k.
 *
 * Time Complexity: O(N + K)
 * Space Complexity: O(K)
 */
public class LC0725_SplitLinkedListInParts {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode[] splitListToParts(ListNode head, int k) {
        int len = 0;
        for (ListNode c = head; c != null; c = c.next) len++;
        int base = len / k, extra = len % k;
        ListNode[] parts = new ListNode[k];
        ListNode cur = head;
        for (int i = 0; i < k && cur != null; i++) {
            parts[i] = cur;
            int width = base + (i < extra ? 1 : 0);
            for (int j = 1; j < width; j++) cur = cur.next;
            ListNode next = cur.next;
            cur.next = null;
            cur = next;
        }
        return parts;
    }

    public static void main(String[] args) {
        LC0725_SplitLinkedListInParts sol = new LC0725_SplitLinkedListInParts();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.splitListToParts(a, 5).length); // 5
    }
}

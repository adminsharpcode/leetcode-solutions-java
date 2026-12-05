/**
 * Problem: 109. Convert Sorted List to Binary Search Tree
 * Difficulty: Medium
 * Category: Linked List, Divide and Conquer, Tree, Binary Search Tree
 *
 * Algorithm:
 * Find list length and simulate inorder traversal advancing global head cursor in O(N) time.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(log N)
 */
public class LC0109_ConvertSortedListToBST {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private ListNode cursor;

    public TreeNode sortedListToBST(ListNode head) {
        int n = 0;
        for (ListNode c = head; c != null; c = c.next) n++;
        cursor = head;
        return build(0, n - 1);
    }

    private TreeNode build(int lo, int hi) {
        if (lo > hi) return null;
        int mid = lo + (hi - lo) / 2;
        TreeNode left = build(lo, mid - 1);
        TreeNode root = new TreeNode(cursor.val);
        cursor = cursor.next;
        root.left = left;
        root.right = build(mid + 1, hi);
        return root;
    }

    public static void main(String[] args) {
        LC0109_ConvertSortedListToBST sol = new LC0109_ConvertSortedListToBST();
        ListNode a = new ListNode(-10); a.next = new ListNode(-3); a.next.next = new ListNode(0);
        System.out.println(sol.sortedListToBST(a).val); // -3
    }
}

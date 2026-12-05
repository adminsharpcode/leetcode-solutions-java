import java.util.*;

/**
 * Problem: 173. Binary Search Tree Iterator
 * Difficulty: Medium
 * Category: Stack, Tree, Design, Binary Search Tree, Iterator
 *
 * Algorithm:
 * Controlled inorder stack holding at most H left-spine ancestors for amortized O(1) next() queries.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(H)
 */
public class LC0173_BSTIterator {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private final Deque<TreeNode> st = new ArrayDeque<>();

    public LC0173_BSTIterator(TreeNode root) { pushLeft(root); }

    private void pushLeft(TreeNode n) {
        while (n != null) { st.push(n); n = n.left; }
    }

    public int next() {
        TreeNode top = st.pop();
        pushLeft(top.right);
        return top.val;
    }

    public boolean hasNext() { return !st.isEmpty(); }

    public static void main(String[] args) {
        TreeNode r = new TreeNode(7); r.left = new TreeNode(3); r.right = new TreeNode(15);
        LC0173_BSTIterator it = new LC0173_BSTIterator(r);
        System.out.println(it.next() + "," + it.next()); // 3,7
    }
}

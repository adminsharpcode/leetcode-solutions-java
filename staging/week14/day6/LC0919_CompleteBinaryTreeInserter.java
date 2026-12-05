import java.util.*;

/**
 * Problem: 919. Complete Binary Tree Inserter
 * Difficulty: Medium
 * Category: Tree, Breadth-First Search, Design, Binary Tree
 *
 * Algorithm:
 * Seed BFS queue with nodes missing at least one child so insert attaches in O(1) time.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0919_CompleteBinaryTreeInserter {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private final TreeNode root;
    private final Deque<TreeNode> incomplete = new ArrayDeque<>();

    public LC0919_CompleteBinaryTreeInserter(TreeNode root) {
        this.root = root;
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        while (!q.isEmpty()) {
            TreeNode n = q.poll();
            if (n.left == null || n.right == null) incomplete.offerLast(n);
            if (n.left != null) q.offer(n.left);
            if (n.right != null) q.offer(n.right);
        }
    }

    public int insert(int val) {
        TreeNode parent = incomplete.peekFirst(), node = new TreeNode(val);
        incomplete.offerLast(node);
        if (parent.left == null) parent.left = node;
        else { parent.right = node; incomplete.pollFirst(); }
        return parent.val;
    }

    public TreeNode get_root() { return root; }

    public static void main(String[] args) {
        TreeNode r = new TreeNode(1);
        LC0919_CompleteBinaryTreeInserter ins = new LC0919_CompleteBinaryTreeInserter(r);
        System.out.println(ins.insert(2)); // 1
    }
}

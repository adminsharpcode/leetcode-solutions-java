import java.util.*;

/**
 * Problem: 589. N-ary Tree Preorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search
 *
 * Algorithm:
 * Recursive preorder appending root value then traversing children left-to-right.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0589_NaryTreePreorderTraversal {
    public static class Node { public int val; public List<Node> children = new ArrayList<>(); public Node(int v){val=v;} }

    public List<Integer> preorder(Node root) {
        List<Integer> res = new ArrayList<>();
        dfs(root, res);
        return res;
    }

    private void dfs(Node n, List<Integer> res) {
        if (n == null) return;
        res.add(n.val);
        if (n.children != null) for (Node c : n.children) dfs(c, res);
    }

    public static void main(String[] args) {
        LC0589_NaryTreePreorderTraversal sol = new LC0589_NaryTreePreorderTraversal();
        Node r = new Node(1); r.children.add(new Node(3)); r.children.add(new Node(2));
        System.out.println(sol.preorder(r)); // [1, 3, 2]
    }
}

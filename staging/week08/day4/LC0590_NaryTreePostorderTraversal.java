import java.util.*;

/**
 * Problem: 590. N-ary Tree Postorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search
 *
 * Algorithm:
 * Recursive postorder visiting children left-to-right before appending node value.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0590_NaryTreePostorderTraversal {
    public static class Node { public int val; public List<Node> children = new ArrayList<>(); public Node(int v){val=v;} }

    public List<Integer> postorder(Node root) {
        List<Integer> res = new ArrayList<>();
        dfs(root, res);
        return res;
    }

    private void dfs(Node n, List<Integer> res) {
        if (n == null) return;
        if (n.children != null) for (Node c : n.children) dfs(c, res);
        res.add(n.val);
    }

    public static void main(String[] args) {
        LC0590_NaryTreePostorderTraversal sol = new LC0590_NaryTreePostorderTraversal();
        Node r = new Node(1); r.children.add(new Node(3)); r.children.add(new Node(2));
        System.out.println(sol.postorder(r)); // [3, 2, 1]
    }
}

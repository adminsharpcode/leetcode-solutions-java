import java.util.*;

/**
 * Problem: 559. Maximum Depth of N-ary Tree
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Recursive DFS returning 1 plus maximum depth across all children.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0559_MaxDepthNaryTree {
    public static class Node { public int val; public List<Node> children = new ArrayList<>(); public Node(int v){val=v;} }

    public int maxDepth(Node root) {
        if (root == null) return 0;
        int best = 0;
        if (root.children != null) for (Node c : root.children) best = Math.max(best, maxDepth(c));
        return 1 + best;
    }

    public static void main(String[] args) {
        LC0559_MaxDepthNaryTree sol = new LC0559_MaxDepthNaryTree();
        Node r = new Node(1); r.children.add(new Node(3));
        System.out.println(sol.maxDepth(r)); // 2
    }
}

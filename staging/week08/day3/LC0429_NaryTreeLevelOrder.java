import java.util.*;

/**
 * Problem: 429. N-ary Tree Level Order Traversal
 * Difficulty: Medium
 * Category: Tree, Breadth-First Search
 *
 * Algorithm:
 * Standard BFS queue iterating over all children lists per tree level.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0429_NaryTreeLevelOrder {
    public static class Node { public int val; public List<Node> children = new ArrayList<>(); public Node(int v){val=v;} }

    public List<List<Integer>> levelOrder(Node root) {
        List<List<Integer>> res = new ArrayList<>();
        if (root == null) return res;
        Queue<Node> q = new LinkedList<>();
        q.offer(root);
        while (!q.isEmpty()) {
            int sz = q.size();
            List<Integer> lvl = new ArrayList<>();
            for (int i = 0; i < sz; i++) {
                Node cur = q.poll(); lvl.add(cur.val);
                if (cur.children != null) for (Node ch : cur.children) q.offer(ch);
            }
            res.add(lvl);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0429_NaryTreeLevelOrder sol = new LC0429_NaryTreeLevelOrder();
        Node r = new Node(1); r.children.add(new Node(3)); r.children.add(new Node(2));
        System.out.println(sol.levelOrder(r));
    }
}

import java.util.*;

/**
 * Problem: 863. All Nodes Distance K in Binary Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * Annotate parent links via DFS, then run undirected BFS outward k hops from target node.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0863_AllNodesDistanceK {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<Integer> distanceK(TreeNode root, TreeNode target, int k) {
        Map<TreeNode, TreeNode> parent = new HashMap<>();
        mapParents(root, null, parent);
        Queue<TreeNode> q = new LinkedList<>();
        Set<TreeNode> seen = new HashSet<>();
        q.offer(target); seen.add(target);
        for (int dist = 0; dist < k && !q.isEmpty(); dist++) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                TreeNode cur = q.poll();
                for (TreeNode nb : new TreeNode[]{cur.left, cur.right, parent.get(cur)}) {
                    if (nb != null && seen.add(nb)) q.offer(nb);
                }
            }
        }
        List<Integer> res = new ArrayList<>();
        while (!q.isEmpty()) res.add(q.poll().val);
        return res;
    }

    private void mapParents(TreeNode n, TreeNode p, Map<TreeNode, TreeNode> map) {
        if (n == null) return;
        map.put(n, p);
        mapParents(n.left, n, map);
        mapParents(n.right, n, map);
    }

    public static void main(String[] args) {
        LC0863_AllNodesDistanceK sol = new LC0863_AllNodesDistanceK();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(5); r.right = new TreeNode(1);
        System.out.println(sol.distanceK(r, r.left, 2)); // [1]
    }
}

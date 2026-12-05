import java.util.*;

/**
 * Problem: 662. Maximum Width of Binary Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * BFS tracking heap-style node index normalized per level to prevent integer overflow.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0662_MaxWidthOfBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private static class Pair { TreeNode node; long idx; Pair(TreeNode n, long i){node=n;idx=i;} }

    public int widthOfBinaryTree(TreeNode root) {
        if (root == null) return 0;
        Queue<Pair> q = new LinkedList<>();
        q.offer(new Pair(root, 0L));
        long maxW = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            long base = q.peek().idx, first = 0, last = 0;
            for (int i = 0; i < sz; i++) {
                Pair p = q.poll();
                long norm = p.idx - base;
                if (i == 0) first = norm;
                if (i == sz - 1) last = norm;
                if (p.node.left != null) q.offer(new Pair(p.node.left, 2 * norm));
                if (p.node.right != null) q.offer(new Pair(p.node.right, 2 * norm + 1));
            }
            maxW = Math.max(maxW, last - first + 1);
        }
        return (int) maxW;
    }

    public static void main(String[] args) {
        LC0662_MaxWidthOfBinaryTree sol = new LC0662_MaxWidthOfBinaryTree();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(3); r.right = new TreeNode(2);
        System.out.println(sol.widthOfBinaryTree(r)); // 2
    }
}

/**
 * Problem: 623. Add One Row to Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * DFS down to depth - 1, inserting new TreeNode(val) layers wrapping existing left and right children.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0623_AddOneRowToTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode addOneRow(TreeNode root, int val, int depth) {
        if (depth == 1) { TreeNode n = new TreeNode(val); n.left = root; return n; }
        insert(root, val, depth, 1);
        return root;
    }

    private void insert(TreeNode node, int val, int target, int cur) {
        if (node == null) return;
        if (cur == target - 1) {
            TreeNode nl = new TreeNode(val); nl.left = node.left; node.left = nl;
            TreeNode nr = new TreeNode(val); nr.right = node.right; node.right = nr;
            return;
        }
        insert(node.left, val, target, cur + 1);
        insert(node.right, val, target, cur + 1);
    }

    public static void main(String[] args) {
        LC0623_AddOneRowToTree sol = new LC0623_AddOneRowToTree();
        TreeNode r = new TreeNode(4); r.left = new TreeNode(2);
        System.out.println(sol.addOneRow(r, 1, 2).left.val); // 1
    }
}

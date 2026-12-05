/**
 * Problem: 606. Construct String from Binary Tree
 * Difficulty: Medium
 * Category: String, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Preorder DFS emitting empty left "()" only when right subtree is non-null to preserve structural uniqueness.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0606_ConstructStringFromBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public String tree2str(TreeNode root) {
        StringBuilder sb = new StringBuilder();
        dfs(root, sb);
        return sb.toString();
    }

    private void dfs(TreeNode n, StringBuilder sb) {
        if (n == null) return;
        sb.append(n.val);
        if (n.left != null || n.right != null) {
            sb.append('('); dfs(n.left, sb); sb.append(')');
            if (n.right != null) { sb.append('('); dfs(n.right, sb); sb.append(')'); }
        }
    }

    public static void main(String[] args) {
        LC0606_ConstructStringFromBinaryTree sol = new LC0606_ConstructStringFromBinaryTree();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(2); r.right = new TreeNode(3);
        System.out.println(sol.tree2str(r)); // 1(2)(3)
    }
}

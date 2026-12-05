import java.util.*;

/**
 * Problem: 106. Construct Binary Tree from Inorder and Postorder Traversal
 * Difficulty: Medium
 * Category: Array, Hash Table, Divide and Conquer, Tree, Binary Tree
 *
 * Algorithm:
 * Read postorder roots right-to-left building right subtree before left subtree using inorder index map.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0106_ConstructTreeInorderPostorder {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private int postIdx;

    public TreeNode buildTree(int[] inorder, int[] postorder) {
        Map<Integer, Integer> idx = new HashMap<>();
        for (int i = 0; i < inorder.length; i++) idx.put(inorder[i], i);
        postIdx = postorder.length - 1;
        return build(postorder, idx, 0, inorder.length - 1);
    }

    private TreeNode build(int[] post, Map<Integer, Integer> idx, int lo, int hi) {
        if (lo > hi) return null;
        TreeNode root = new TreeNode(post[postIdx--]);
        int mid = idx.get(root.val);
        root.right = build(post, idx, mid + 1, hi);
        root.left = build(post, idx, lo, mid - 1);
        return root;
    }

    public static void main(String[] args) {
        LC0106_ConstructTreeInorderPostorder sol = new LC0106_ConstructTreeInorderPostorder();
        System.out.println(sol.buildTree(new int[]{9,3,15,20,7}, new int[]{9,15,7,20,3}).val); // 3
    }
}

import java.util.*;

/**
 * Problem: 501. Find Mode in Binary Search Tree
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Binary Search Tree
 *
 * Algorithm:
 * Inorder traversal counts consecutive identical BST values updating max run modes dynamically.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0501_FindModeInBST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private Integer prevVal = null;
    private int curCount = 0, maxCount = 0;
    private final List<Integer> modes = new ArrayList<>();

    public int[] findMode(TreeNode root) {
        prevVal = null; curCount = 0; maxCount = 0; modes.clear();
        inorder(root);
        int[] out = new int[modes.size()];
        for (int i = 0; i < out.length; i++) out[i] = modes.get(i);
        return out;
    }

    private void inorder(TreeNode n) {
        if (n == null) return;
        inorder(n.left);
        curCount = (prevVal != null && prevVal == n.val) ? curCount + 1 : 1;
        prevVal = n.val;
        if (curCount > maxCount) { maxCount = curCount; modes.clear(); modes.add(n.val); }
        else if (curCount == maxCount) modes.add(n.val);
        inorder(n.right);
    }

    public static void main(String[] args) {
        LC0501_FindModeInBST sol = new LC0501_FindModeInBST();
        TreeNode r = new TreeNode(1); r.right = new TreeNode(2); r.right.left = new TreeNode(2);
        System.out.println(Arrays.toString(sol.findMode(r))); // [2]
    }
}

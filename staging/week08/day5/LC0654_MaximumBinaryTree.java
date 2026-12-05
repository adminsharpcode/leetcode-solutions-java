import java.util.*;

/**
 * Problem: 654. Maximum Binary Tree
 * Difficulty: Medium
 * Category: Array, Divide and Conquer, Stack, Tree, Monotonic Stack
 *
 * Algorithm:
 * Monotonic decreasing stack attaches smaller nodes as right children and sets popped nodes as left children in O(N).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0654_MaximumBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode constructMaximumBinaryTree(int[] nums) {
        Deque<TreeNode> st = new ArrayDeque<>();
        for (int num : nums) {
            TreeNode cur = new TreeNode(num);
            while (!st.isEmpty() && st.peek().val < num) cur.left = st.pop();
            if (!st.isEmpty()) st.peek().right = cur;
            st.push(cur);
        }
        TreeNode root = null;
        while (!st.isEmpty()) root = st.pop();
        return root;
    }

    public static void main(String[] args) {
        LC0654_MaximumBinaryTree sol = new LC0654_MaximumBinaryTree();
        System.out.println(sol.constructMaximumBinaryTree(new int[]{3,2,1,6,0,5}).val); // 6
    }
}

/**
 * Problem: 968. Binary Tree Cameras
 * Difficulty: Hard
 * Category: Dynamic Programming, Tree, Depth-First Search
 *
 * Algorithm:
 * Greedy postorder states: 0 = needs camera, 1 = has camera, 2 = covered; place cameras bottom-up on parents of state 0.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0968_BinaryTreeCameras {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private int cameras = 0;

    public int minCameraCover(TreeNode root) {
        cameras = 0;
        if (dfs(root) == 0) cameras++;
        return cameras;
    }

    private int dfs(TreeNode n) {
        if (n == null) return 2;
        int l = dfs(n.left), r = dfs(n.right);
        if (l == 0 || r == 0) { cameras++; return 1; }
        return (l == 1 || r == 1) ? 2 : 0;
    }

    public static void main(String[] args) {
        LC0968_BinaryTreeCameras sol = new LC0968_BinaryTreeCameras();
        TreeNode r = new TreeNode(0); r.left = new TreeNode(0); r.left.left = new TreeNode(0);
        System.out.println(sol.minCameraCover(r)); // 1
    }
}

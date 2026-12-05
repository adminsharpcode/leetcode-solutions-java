WEEK_NUM = 8
WEEK_THEME = "Binary Trees, BST & N-ary Trees"

DAYS = {
    1: [
        ("LC0094_BinaryTreeInorderTraversal.java", "LC0094 Binary Tree Inorder Traversal", """import java.util.*;

/**
 * Problem: 94. Binary Tree Inorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Iterative explicit stack descending left spine before visiting node and moving to right subtree.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0094_BinaryTreeInorderTraversal {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<Integer> inorderTraversal(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        Deque<TreeNode> st = new ArrayDeque<>();
        TreeNode cur = root;
        while (cur != null || !st.isEmpty()) {
            while (cur != null) { st.push(cur); cur = cur.left; }
            cur = st.pop();
            res.add(cur.val);
            cur = cur.right;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0094_BinaryTreeInorderTraversal sol = new LC0094_BinaryTreeInorderTraversal();
        TreeNode r = new TreeNode(1); r.right = new TreeNode(2); r.right.left = new TreeNode(3);
        System.out.println(sol.inorderTraversal(r)); // [1, 3, 2]
    }
}
"""),
        ("LC0095_UniqueBinarySearchTreesII.java", "LC0095 Unique Binary Search Trees II", """import java.util.*;

/**
 * Problem: 95. Unique Binary Search Trees II
 * Difficulty: Medium
 * Category: Dynamic Programming, Backtracking, Tree, Binary Search Tree
 *
 * Algorithm:
 * Recursively pick each i in [lo..hi] as root and cross-product all left and right BST subtrees.
 *
 * Time Complexity: O(4^N)
 * Space Complexity: O(4^N)
 */
public class LC0095_UniqueBinarySearchTreesII {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<TreeNode> generateTrees(int n) {
        return build(1, n);
    }

    private List<TreeNode> build(int lo, int hi) {
        List<TreeNode> res = new ArrayList<>();
        if (lo > hi) { res.add(null); return res; }
        for (int i = lo; i <= hi; i++) {
            for (TreeNode l : build(lo, i - 1)) {
                for (TreeNode r : build(i + 1, hi)) {
                    TreeNode root = new TreeNode(i);
                    root.left = l; root.right = r;
                    res.add(root);
                }
            }
        }
        return res;
    }

    public static void main(String[] args) {
        LC0095_UniqueBinarySearchTreesII sol = new LC0095_UniqueBinarySearchTreesII();
        System.out.println(sol.generateTrees(3).size()); // 5
    }
}
"""),
        ("LC0096_UniqueBinarySearchTrees.java", "LC0096 Unique Binary Search Trees", """/**
 * Problem: 96. Unique Binary Search Trees
 * Difficulty: Medium
 * Category: Math, Dynamic Programming, Tree, Binary Search Tree
 *
 * Algorithm:
 * Catalan recurrence dp[i] = sum(dp[j] * dp[i - 1 - j]) over left subtree sizes j.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0096_UniqueBinarySearchTrees {
    public int numTrees(int n) {
        int[] dp = new int[n + 1];
        dp[0] = 1; dp[1] = 1;
        for (int i = 2; i <= n; i++) {
            for (int j = 0; j < i; j++) dp[i] += dp[j] * dp[i - 1 - j];
        }
        return dp[n];
    }

    public static void main(String[] args) {
        LC0096_UniqueBinarySearchTrees sol = new LC0096_UniqueBinarySearchTrees();
        System.out.println(sol.numTrees(3)); // 5
    }
}
"""),
        ("LC0099_RecoverBinarySearchTree.java", "LC0099 Recover Binary Search Tree", """/**
 * Problem: 99. Recover Binary Search Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Search Tree
 *
 * Algorithm:
 * Inorder DFS tracking predecessor finds the two inverted nodes where prev.val > cur.val and swaps values.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0099_RecoverBinarySearchTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private TreeNode first, second, prev;

    public void recoverTree(TreeNode root) {
        first = second = prev = null;
        inorder(root);
        int tmp = first.val; first.val = second.val; second.val = tmp;
    }

    private void inorder(TreeNode node) {
        if (node == null) return;
        inorder(node.left);
        if (prev != null && prev.val > node.val) {
            if (first == null) first = prev;
            second = node;
        }
        prev = node;
        inorder(node.right);
    }

    public static void main(String[] args) {
        LC0099_RecoverBinarySearchTree sol = new LC0099_RecoverBinarySearchTree();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(3); r.left.right = new TreeNode(2);
        sol.recoverTree(r);
        System.out.println(r.val); // 3
    }
}
"""),
        ("LC0106_ConstructTreeInorderPostorder.java", "LC0106 Construct Binary Tree from Inorder and Postorder Traversal", """import java.util.*;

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
"""),
        ("LC0107_BinaryTreeLevelOrderII.java", "LC0107 Binary Tree Level Order Traversal II", """import java.util.*;

/**
 * Problem: 107. Binary Tree Level Order Traversal II
 * Difficulty: Medium
 * Category: Tree, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * Standard BFS level-order queue prepending each finished level to LinkedList for bottom-up output.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0107_BinaryTreeLevelOrderII {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<List<Integer>> levelOrderBottom(TreeNode root) {
        LinkedList<List<Integer>> res = new LinkedList<>();
        if (root == null) return res;
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        while (!q.isEmpty()) {
            int sz = q.size();
            List<Integer> lvl = new ArrayList<>();
            for (int i = 0; i < sz; i++) {
                TreeNode n = q.poll(); lvl.add(n.val);
                if (n.left != null) q.offer(n.left);
                if (n.right != null) q.offer(n.right);
            }
            res.addFirst(lvl);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0107_BinaryTreeLevelOrderII sol = new LC0107_BinaryTreeLevelOrderII();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(9); r.right = new TreeNode(20);
        System.out.println(sol.levelOrderBottom(r));
    }
}
""")
    ],
    2: [
        ("LC0109_ConvertSortedListToBST.java", "LC0109 Convert Sorted List to Binary Search Tree", """/**
 * Problem: 109. Convert Sorted List to Binary Search Tree
 * Difficulty: Medium
 * Category: Linked List, Divide and Conquer, Tree, Binary Search Tree
 *
 * Algorithm:
 * Find list length and simulate inorder traversal advancing global head cursor in O(N) time.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(log N)
 */
public class LC0109_ConvertSortedListToBST {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private ListNode cursor;

    public TreeNode sortedListToBST(ListNode head) {
        int n = 0;
        for (ListNode c = head; c != null; c = c.next) n++;
        cursor = head;
        return build(0, n - 1);
    }

    private TreeNode build(int lo, int hi) {
        if (lo > hi) return null;
        int mid = lo + (hi - lo) / 2;
        TreeNode left = build(lo, mid - 1);
        TreeNode root = new TreeNode(cursor.val);
        cursor = cursor.next;
        root.left = left;
        root.right = build(mid + 1, hi);
        return root;
    }

    public static void main(String[] args) {
        LC0109_ConvertSortedListToBST sol = new LC0109_ConvertSortedListToBST();
        ListNode a = new ListNode(-10); a.next = new ListNode(-3); a.next.next = new ListNode(0);
        System.out.println(sol.sortedListToBST(a).val); // -3
    }
}
"""),
        ("LC0117_PopulatingNextRightPointersII.java", "LC0117 Populating Next Right Pointers in Each Node II", """/**
 * Problem: 117. Populating Next Right Pointers in Each Node II
 * Difficulty: Medium
 * Category: Linked List, Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Iterate level by level stitching next level's children onto a sentinel dummy node in O(1) extra space.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0117_PopulatingNextRightPointersII {
    public static class Node { int val; Node left, right, next; Node(int v){val=v;} }

    public Node connect(Node root) {
        Node cur = root;
        while (cur != null) {
            Node dummy = new Node(0), tail = dummy;
            while (cur != null) {
                if (cur.left != null) { tail.next = cur.left; tail = tail.next; }
                if (cur.right != null) { tail.next = cur.right; tail = tail.next; }
                cur = cur.next;
            }
            cur = dummy.next;
        }
        return root;
    }

    public static void main(String[] args) {
        LC0117_PopulatingNextRightPointersII sol = new LC0117_PopulatingNextRightPointersII();
        Node r = new Node(1); r.left = new Node(2); r.right = new Node(3);
        System.out.println(sol.connect(r).left.next.val); // 3
    }
}
"""),
        ("LC0173_BSTIterator.java", "LC0173 Binary Search Tree Iterator", """import java.util.*;

/**
 * Problem: 173. Binary Search Tree Iterator
 * Difficulty: Medium
 * Category: Stack, Tree, Design, Binary Search Tree, Iterator
 *
 * Algorithm:
 * Controlled inorder stack holding at most H left-spine ancestors for amortized O(1) next() queries.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(H)
 */
public class LC0173_BSTIterator {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private final Deque<TreeNode> st = new ArrayDeque<>();

    public LC0173_BSTIterator(TreeNode root) { pushLeft(root); }

    private void pushLeft(TreeNode n) {
        while (n != null) { st.push(n); n = n.left; }
    }

    public int next() {
        TreeNode top = st.pop();
        pushLeft(top.right);
        return top.val;
    }

    public boolean hasNext() { return !st.isEmpty(); }

    public static void main(String[] args) {
        TreeNode r = new TreeNode(7); r.left = new TreeNode(3); r.right = new TreeNode(15);
        LC0173_BSTIterator it = new LC0173_BSTIterator(r);
        System.out.println(it.next() + "," + it.next()); // 3,7
    }
}
"""),
        ("LC0222_CountCompleteTreeNodes.java", "LC0222 Count Complete Tree Nodes", """/**
 * Problem: 222. Count Complete Tree Nodes
 * Difficulty: Easy
 * Category: Binary Search, Tree, Binary Tree
 *
 * Algorithm:
 * Compare extreme left and right depths; full subtrees resolve directly via (1 << h) - 1 in O(log^2 N).
 *
 * Time Complexity: O(log^2 N)
 * Space Complexity: O(log N)
 */
public class LC0222_CountCompleteTreeNodes {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int countNodes(TreeNode root) {
        if (root == null) return 0;
        int lh = leftDepth(root), rh = rightDepth(root);
        if (lh == rh) return (1 << lh) - 1;
        return 1 + countNodes(root.left) + countNodes(root.right);
    }

    private int leftDepth(TreeNode n) { return n == null ? 0 : 1 + leftDepth(n.left); }
    private int rightDepth(TreeNode n) { return n == null ? 0 : 1 + rightDepth(n.right); }

    public static void main(String[] args) {
        LC0222_CountCompleteTreeNodes sol = new LC0222_CountCompleteTreeNodes();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(2); r.right = new TreeNode(3);
        System.out.println(sol.countNodes(r)); // 3
    }
}
"""),
        ("LC0257_BinaryTreePaths.java", "LC0257 Binary Tree Paths", """import java.util.*;

/**
 * Problem: 257. Binary Tree Paths
 * Difficulty: Easy
 * Category: String, Backtracking, Tree, Depth-First Search
 *
 * Algorithm:
 * Root-to-leaf DFS accumulating path prefix and appending leaf paths into result list.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0257_BinaryTreePaths {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<String> binaryTreePaths(TreeNode root) {
        List<String> res = new ArrayList<>();
        dfs(root, new StringBuilder(), res);
        return res;
    }

    private void dfs(TreeNode n, StringBuilder sb, List<String> res) {
        if (n == null) return;
        int len = sb.length();
        if (len > 0) sb.append("->");
        sb.append(n.val);
        if (n.left == null && n.right == null) res.add(sb.toString());
        else { dfs(n.left, sb, res); dfs(n.right, sb, res); }
        sb.setLength(len);
    }

    public static void main(String[] args) {
        LC0257_BinaryTreePaths sol = new LC0257_BinaryTreePaths();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(2); r.right = new TreeNode(3);
        System.out.println(sol.binaryTreePaths(r));
    }
}
"""),
        ("LC0404_SumOfLeftLeaves.java", "LC0404 Sum of Left Leaves", """/**
 * Problem: 404. Sum of Left Leaves
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * DFS passing isLeft flag down to detect leaf nodes attached as left children.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0404_SumOfLeftLeaves {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int sumOfLeftLeaves(TreeNode root) {
        return dfs(root, false);
    }

    private int dfs(TreeNode n, boolean isLeft) {
        if (n == null) return 0;
        if (n.left == null && n.right == null) return isLeft ? n.val : 0;
        return dfs(n.left, true) + dfs(n.right, false);
    }

    public static void main(String[] args) {
        LC0404_SumOfLeftLeaves sol = new LC0404_SumOfLeftLeaves();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(9); r.right = new TreeNode(20);
        System.out.println(sol.sumOfLeftLeaves(r)); // 9
    }
}
""")
    ],
    3: [
        ("LC0429_NaryTreeLevelOrder.java", "LC0429 N-ary Tree Level Order Traversal", """import java.util.*;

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
"""),
        ("LC0437_PathSumIII.java", "LC0437 Path Sum III", """import java.util.*;

/**
 * Problem: 437. Path Sum III
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Prefix-sum frequency map along root-to-node DFS paths using long sums to prevent overflow.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0437_PathSumIII {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int pathSum(TreeNode root, int targetSum) {
        Map<Long, Integer> pref = new HashMap<>();
        pref.put(0L, 1);
        return dfs(root, 0L, targetSum, pref);
    }

    private int dfs(TreeNode n, long cur, int target, Map<Long, Integer> pref) {
        if (n == null) return 0;
        cur += n.val;
        int count = pref.getOrDefault(cur - target, 0);
        pref.merge(cur, 1, Integer::sum);
        count += dfs(n.left, cur, target, pref) + dfs(n.right, cur, target, pref);
        pref.put(cur, pref.get(cur) - 1);
        return count;
    }

    public static void main(String[] args) {
        LC0437_PathSumIII sol = new LC0437_PathSumIII();
        TreeNode r = new TreeNode(10); r.left = new TreeNode(5); r.right = new TreeNode(-3);
        System.out.println(sol.pathSum(r, 7)); // 1 (10 + -3)
    }
}
"""),
        ("LC0501_FindModeInBST.java", "LC0501 Find Mode in Binary Search Tree", """import java.util.*;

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
"""),
        ("LC0508_MostFrequentSubtreeSum.java", "LC0508 Most Frequent Subtree Sum", """import java.util.*;

/**
 * Problem: 508. Most Frequent Subtree Sum
 * Difficulty: Medium
 * Category: Hash Table, Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Postorder DFS summing subtrees into frequency HashMap while tracking max frequency.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0508_MostFrequentSubtreeSum {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private int maxFreq = 0;

    public int[] findFrequentTreeSum(TreeNode root) {
        Map<Integer, Integer> freq = new HashMap<>();
        maxFreq = 0;
        dfs(root, freq);
        List<Integer> res = new ArrayList<>();
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) {
            if (e.getValue() == maxFreq) res.add(e.getKey());
        }
        return res.stream().mapToInt(Integer::intValue).toArray();
    }

    private int dfs(TreeNode n, Map<Integer, Integer> freq) {
        if (n == null) return 0;
        int s = n.val + dfs(n.left, freq) + dfs(n.right, freq);
        int f = freq.merge(s, 1, Integer::sum);
        maxFreq = Math.max(maxFreq, f);
        return s;
    }

    public static void main(String[] args) {
        LC0508_MostFrequentSubtreeSum sol = new LC0508_MostFrequentSubtreeSum();
        TreeNode r = new TreeNode(5); r.left = new TreeNode(2); r.right = new TreeNode(-3);
        System.out.println(Arrays.toString(sol.findFrequentTreeSum(r)));
    }
}
"""),
        ("LC0513_FindBottomLeftTreeValue.java", "LC0513 Find Bottom Left Tree Value", """import java.util.*;

/**
 * Problem: 513. Find Bottom Left Tree Value
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * Right-to-left BFS traversal terminates with the bottommost leftmost node processed last.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0513_FindBottomLeftTreeValue {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int findBottomLeftValue(TreeNode root) {
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        int last = root.val;
        while (!q.isEmpty()) {
            TreeNode n = q.poll();
            last = n.val;
            if (n.right != null) q.offer(n.right);
            if (n.left != null) q.offer(n.left);
        }
        return last;
    }

    public static void main(String[] args) {
        LC0513_FindBottomLeftTreeValue sol = new LC0513_FindBottomLeftTreeValue();
        TreeNode r = new TreeNode(2); r.left = new TreeNode(1); r.right = new TreeNode(3);
        System.out.println(sol.findBottomLeftValue(r)); // 1
    }
}
"""),
        ("LC0515_LargestValueInEachTreeRow.java", "LC0515 Find Largest Value in Each Tree Row", """import java.util.*;

/**
 * Problem: 515. Find Largest Value in Each Tree Row
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * BFS queue computing level-wise maximum value per row.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0515_LargestValueInEachTreeRow {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<Integer> largestValues(TreeNode root) {
        List<Integer> res = new ArrayList<>();
        if (root == null) return res;
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        while (!q.isEmpty()) {
            int sz = q.size(), max = Integer.MIN_VALUE;
            for (int i = 0; i < sz; i++) {
                TreeNode n = q.poll();
                max = Math.max(max, n.val);
                if (n.left != null) q.offer(n.left);
                if (n.right != null) q.offer(n.right);
            }
            res.add(max);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0515_LargestValueInEachTreeRow sol = new LC0515_LargestValueInEachTreeRow();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(3); r.right = new TreeNode(2);
        System.out.println(sol.largestValues(r)); // [1, 3]
    }
}
""")
    ],
    4: [
        ("LC0530_MinAbsDifferenceInBST.java", "LC0530 Minimum Absolute Difference in BST", """/**
 * Problem: 530. Minimum Absolute Difference in BST
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Binary Search Tree
 *
 * Algorithm:
 * Inorder BST traversal yields strictly sorted sequence; check consecutive node differences.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0530_MinAbsDifferenceInBST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private Integer prev = null;
    private int minDiff = Integer.MAX_VALUE;

    public int getMinimumDifference(TreeNode root) {
        prev = null; minDiff = Integer.MAX_VALUE;
        inorder(root);
        return minDiff;
    }

    private void inorder(TreeNode n) {
        if (n == null) return;
        inorder(n.left);
        if (prev != null) minDiff = Math.min(minDiff, n.val - prev);
        prev = n.val;
        inorder(n.right);
    }

    public static void main(String[] args) {
        LC0530_MinAbsDifferenceInBST sol = new LC0530_MinAbsDifferenceInBST();
        TreeNode r = new TreeNode(4); r.left = new TreeNode(2); r.right = new TreeNode(6);
        System.out.println(sol.getMinimumDifference(r)); // 2
    }
}
"""),
        ("LC0559_MaxDepthNaryTree.java", "LC0559 Maximum Depth of N-ary Tree", """import java.util.*;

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
"""),
        ("LC0589_NaryTreePreorderTraversal.java", "LC0589 N-ary Tree Preorder Traversal", """import java.util.*;

/**
 * Problem: 589. N-ary Tree Preorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search
 *
 * Algorithm:
 * Recursive preorder appending root value then traversing children left-to-right.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0589_NaryTreePreorderTraversal {
    public static class Node { public int val; public List<Node> children = new ArrayList<>(); public Node(int v){val=v;} }

    public List<Integer> preorder(Node root) {
        List<Integer> res = new ArrayList<>();
        dfs(root, res);
        return res;
    }

    private void dfs(Node n, List<Integer> res) {
        if (n == null) return;
        res.add(n.val);
        if (n.children != null) for (Node c : n.children) dfs(c, res);
    }

    public static void main(String[] args) {
        LC0589_NaryTreePreorderTraversal sol = new LC0589_NaryTreePreorderTraversal();
        Node r = new Node(1); r.children.add(new Node(3)); r.children.add(new Node(2));
        System.out.println(sol.preorder(r)); // [1, 3, 2]
    }
}
"""),
        ("LC0590_NaryTreePostorderTraversal.java", "LC0590 N-ary Tree Postorder Traversal", """import java.util.*;

/**
 * Problem: 590. N-ary Tree Postorder Traversal
 * Difficulty: Easy
 * Category: Stack, Tree, Depth-First Search
 *
 * Algorithm:
 * Recursive postorder visiting children left-to-right before appending node value.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0590_NaryTreePostorderTraversal {
    public static class Node { public int val; public List<Node> children = new ArrayList<>(); public Node(int v){val=v;} }

    public List<Integer> postorder(Node root) {
        List<Integer> res = new ArrayList<>();
        dfs(root, res);
        return res;
    }

    private void dfs(Node n, List<Integer> res) {
        if (n == null) return;
        if (n.children != null) for (Node c : n.children) dfs(c, res);
        res.add(n.val);
    }

    public static void main(String[] args) {
        LC0590_NaryTreePostorderTraversal sol = new LC0590_NaryTreePostorderTraversal();
        Node r = new Node(1); r.children.add(new Node(3)); r.children.add(new Node(2));
        System.out.println(sol.postorder(r)); // [3, 2, 1]
    }
}
"""),
        ("LC0606_ConstructStringFromBinaryTree.java", "LC0606 Construct String from Binary Tree", """/**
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
"""),
        ("LC0623_AddOneRowToTree.java", "LC0623 Add One Row to Tree", """/**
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
""")
    ],
    5: [
        ("LC0637_AverageOfLevelsInBinaryTree.java", "LC0637 Average of Levels in Binary Tree", """import java.util.*;

/**
 * Problem: 637. Average of Levels in Binary Tree
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * BFS level-order queue summing values as double to avoid int32 overflow and dividing by level width.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0637_AverageOfLevelsInBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<Double> averageOfLevels(TreeNode root) {
        List<Double> res = new ArrayList<>();
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        while (!q.isEmpty()) {
            int sz = q.size(); double sum = 0;
            for (int i = 0; i < sz; i++) {
                TreeNode n = q.poll(); sum += n.val;
                if (n.left != null) q.offer(n.left);
                if (n.right != null) q.offer(n.right);
            }
            res.add(sum / sz);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0637_AverageOfLevelsInBinaryTree sol = new LC0637_AverageOfLevelsInBinaryTree();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(9); r.right = new TreeNode(20);
        System.out.println(sol.averageOfLevels(r)); // [3.0, 14.5]
    }
}
"""),
        ("LC0653_TwoSumIVBST.java", "LC0653 Two Sum IV - Input is a BST", """import java.util.*;

/**
 * Problem: 653. Two Sum IV - Input is a BST
 * Difficulty: Easy
 * Category: Hash Table, Two Pointers, Tree, Binary Search Tree
 *
 * Algorithm:
 * DFS traversing BST while checking complement (k - node.val) against a HashSet.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0653_TwoSumIVBST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public boolean findTarget(TreeNode root, int k) {
        return dfs(root, k, new HashSet<>());
    }

    private boolean dfs(TreeNode n, int k, Set<Integer> seen) {
        if (n == null) return false;
        if (seen.contains(k - n.val)) return true;
        seen.add(n.val);
        return dfs(n.left, k, seen) || dfs(n.right, k, seen);
    }

    public static void main(String[] args) {
        LC0653_TwoSumIVBST sol = new LC0653_TwoSumIVBST();
        TreeNode r = new TreeNode(5); r.left = new TreeNode(3); r.right = new TreeNode(6);
        System.out.println(sol.findTarget(r, 9)); // true
    }
}
"""),
        ("LC0654_MaximumBinaryTree.java", "LC0654 Maximum Binary Tree", """import java.util.*;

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
"""),
        ("LC0662_MaxWidthOfBinaryTree.java", "LC0662 Maximum Width of Binary Tree", """import java.util.*;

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
"""),
        ("LC0669_TrimABinarySearchTree.java", "LC0669 Trim a Binary Search Tree", """/**
 * Problem: 669. Trim a Binary Search Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Search Tree
 *
 * Algorithm:
 * Prune out-of-range BST subtrees directly using BST ordering invariant.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0669_TrimABinarySearchTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode trimBST(TreeNode root, int low, int high) {
        if (root == null) return null;
        if (root.val < low) return trimBST(root.right, low, high);
        if (root.val > high) return trimBST(root.left, low, high);
        root.left = trimBST(root.left, low, high);
        root.right = trimBST(root.right, low, high);
        return root;
    }

    public static void main(String[] args) {
        LC0669_TrimABinarySearchTree sol = new LC0669_TrimABinarySearchTree();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(0); r.right = new TreeNode(2);
        System.out.println(sol.trimBST(r, 1, 2).left); // null
    }
}
"""),
        ("LC0671_SecondMinNodeInBinaryTree.java", "LC0671 Second Minimum Node In a Binary Tree", """/**
 * Problem: 671. Second Minimum Node In a Binary Tree
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Since root.val is minimum, DFS searches branches matching root.val for smallest value strictly > root.val.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0671_SecondMinNodeInBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int findSecondMinimumValue(TreeNode root) {
        long res = dfs(root, root.val);
        return res == Long.MAX_VALUE ? -1 : (int) res;
    }

    private long dfs(TreeNode n, int minVal) {
        if (n == null) return Long.MAX_VALUE;
        if (n.val > minVal) return n.val;
        return Math.min(dfs(n.left, minVal), dfs(n.right, minVal));
    }

    public static void main(String[] args) {
        LC0671_SecondMinNodeInBinaryTree sol = new LC0671_SecondMinNodeInBinaryTree();
        TreeNode r = new TreeNode(2); r.left = new TreeNode(2); r.right = new TreeNode(5);
        System.out.println(sol.findSecondMinimumValue(r)); // 5
    }
}
""")
    ],
    6: [
        ("LC0687_LongestUnivaluePath.java", "LC0687 Longest Univalue Path", """/**
 * Problem: 687. Longest Univalue Path
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Postorder DFS computes unidirectional arm lengths matching parent value and updates max inverted-V sum.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0687_LongestUnivaluePath {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private int best = 0;

    public int longestUnivaluePath(TreeNode root) {
        best = 0;
        dfs(root);
        return best;
    }

    private int dfs(TreeNode n) {
        if (n == null) return 0;
        int l = dfs(n.left), r = dfs(n.right);
        int armL = (n.left != null && n.left.val == n.val) ? l + 1 : 0;
        int armR = (n.right != null && n.right.val == n.val) ? r + 1 : 0;
        best = Math.max(best, armL + armR);
        return Math.max(armL, armR);
    }

    public static void main(String[] args) {
        LC0687_LongestUnivaluePath sol = new LC0687_LongestUnivaluePath();
        TreeNode r = new TreeNode(5); r.left = new TreeNode(5); r.right = new TreeNode(5);
        System.out.println(sol.longestUnivaluePath(r)); // 2
    }
}
"""),
        ("LC0700_SearchInABST.java", "LC0700 Search in a Binary Search Tree", """/**
 * Problem: 700. Search in a Binary Search Tree
 * Difficulty: Easy
 * Category: Tree, Binary Search Tree, Binary Tree
 *
 * Algorithm:
 * Iterative BST descent choosing left or right child in O(1) space.
 *
 * Time Complexity: O(H)
 * Space Complexity: O(1)
 */
public class LC0700_SearchInABST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode searchBST(TreeNode root, int val) {
        while (root != null && root.val != val) {
            root = (val < root.val) ? root.left : root.right;
        }
        return root;
    }

    public static void main(String[] args) {
        LC0700_SearchInABST sol = new LC0700_SearchInABST();
        TreeNode r = new TreeNode(4); r.left = new TreeNode(2); r.right = new TreeNode(7);
        System.out.println(sol.searchBST(r, 2).val); // 2
    }
}
"""),
        ("LC0701_InsertIntoABST.java", "LC0701 Insert into a Binary Search Tree", """/**
 * Problem: 701. Insert into a Binary Search Tree
 * Difficulty: Medium
 * Category: Tree, Binary Search Tree, Binary Tree
 *
 * Algorithm:
 * Traverse down BST to null insertion leaf and attach new TreeNode.
 *
 * Time Complexity: O(H)
 * Space Complexity: O(H)
 */
public class LC0701_InsertIntoABST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode insertIntoBST(TreeNode root, int val) {
        if (root == null) return new TreeNode(val);
        if (val < root.val) root.left = insertIntoBST(root.left, val);
        else root.right = insertIntoBST(root.right, val);
        return root;
    }

    public static void main(String[] args) {
        LC0701_InsertIntoABST sol = new LC0701_InsertIntoABST();
        TreeNode r = new TreeNode(4);
        System.out.println(sol.insertIntoBST(r, 5).right.val); // 5
    }
}
"""),
        ("LC0814_BinaryTreePruning.java", "LC0814 Binary Tree Pruning", """/**
 * Problem: 814. Binary Tree Pruning
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Postorder DFS trims both children before pruning zero-valued leaf subtrees bottom-up.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0814_BinaryTreePruning {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public TreeNode pruneTree(TreeNode root) {
        if (root == null) return null;
        root.left = pruneTree(root.left);
        root.right = pruneTree(root.right);
        return (root.val == 0 && root.left == null && root.right == null) ? null : root;
    }

    public static void main(String[] args) {
        LC0814_BinaryTreePruning sol = new LC0814_BinaryTreePruning();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(0); r.right = new TreeNode(1);
        System.out.println(sol.pruneTree(r).left); // null
    }
}
"""),
        ("LC0863_AllNodesDistanceK.java", "LC0863 All Nodes Distance K in Binary Tree", """import java.util.*;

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
"""),
        ("LC0872_LeafSimilarTrees.java", "LC0872 Leaf-Similar Trees", """import java.util.*;

/**
 * Problem: 872. Leaf-Similar Trees
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Collect left-to-right leaf value lists via DFS for both trees and compare list equality.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC0872_LeafSimilarTrees {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public boolean leafSimilar(TreeNode root1, TreeNode root2) {
        List<Integer> l1 = new ArrayList<>(), l2 = new ArrayList<>();
        collect(root1, l1);
        collect(root2, l2);
        return l1.equals(l2);
    }

    private void collect(TreeNode n, List<Integer> list) {
        if (n == null) return;
        if (n.left == null && n.right == null) list.add(n.val);
        collect(n.left, list);
        collect(n.right, list);
    }

    public static void main(String[] args) {
        LC0872_LeafSimilarTrees sol = new LC0872_LeafSimilarTrees();
        TreeNode t1 = new TreeNode(1); t1.left = new TreeNode(2);
        TreeNode t2 = new TreeNode(3); t2.right = new TreeNode(2);
        System.out.println(sol.leafSimilar(t1, t2)); // true
    }
}
""")
    ],
    7: [
        ("LC0938_RangeSumOfBST.java", "LC0938 Range Sum of BST", """/**
 * Problem: 938. Range Sum of BST
 * Difficulty: Easy
 * Category: Tree, Depth-First Search, Binary Search Tree
 *
 * Algorithm:
 * BST-pruned DFS skipping left branch below low and right branch above high.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0938_RangeSumOfBST {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int rangeSumBST(TreeNode root, int low, int high) {
        if (root == null) return 0;
        if (root.val < low) return rangeSumBST(root.right, low, high);
        if (root.val > high) return rangeSumBST(root.left, low, high);
        return root.val + rangeSumBST(root.left, low, high) + rangeSumBST(root.right, low, high);
    }

    public static void main(String[] args) {
        LC0938_RangeSumOfBST sol = new LC0938_RangeSumOfBST();
        TreeNode r = new TreeNode(10); r.left = new TreeNode(5); r.right = new TreeNode(15);
        System.out.println(sol.rangeSumBST(r, 7, 15)); // 25
    }
}
"""),
        ("LC0958_CheckCompletenessOfBinaryTree.java", "LC0958 Check Completeness of a Binary Tree", """import java.util.*;

/**
 * Problem: 958. Check Completeness of a Binary Tree
 * Difficulty: Medium
 * Category: Tree, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * BFS pushing null children; a complete binary tree must see no non-null node after encountering null.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0958_CheckCompletenessOfBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public boolean isCompleteTree(TreeNode root) {
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        boolean seenNull = false;
        while (!q.isEmpty()) {
            TreeNode n = q.poll();
            if (n == null) seenNull = true;
            else {
                if (seenNull) return false;
                q.offer(n.left);
                q.offer(n.right);
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0958_CheckCompletenessOfBinaryTree sol = new LC0958_CheckCompletenessOfBinaryTree();
        TreeNode r = new TreeNode(1); r.left = new TreeNode(2); r.right = new TreeNode(3);
        System.out.println(sol.isCompleteTree(r)); // true
    }
}
"""),
        ("LC0968_BinaryTreeCameras.java", "LC0968 Binary Tree Cameras", """/**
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
"""),
        ("LC0979_DistributeCoinsInBinaryTree.java", "LC0979 Distribute Coins in Binary Tree", """/**
 * Problem: 979. Distribute Coins in Binary Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Binary Tree
 *
 * Algorithm:
 * Postorder DFS sums edge flows abs(leftBalance) + abs(rightBalance) representing coins crossing each link.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC0979_DistributeCoinsInBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private int moves = 0;

    public int distributeCoins(TreeNode root) {
        moves = 0;
        dfs(root);
        return moves;
    }

    private int dfs(TreeNode n) {
        if (n == null) return 0;
        int l = dfs(n.left), r = dfs(n.right);
        moves += Math.abs(l) + Math.abs(r);
        return n.val + l + r - 1;
    }

    public static void main(String[] args) {
        LC0979_DistributeCoinsInBinaryTree sol = new LC0979_DistributeCoinsInBinaryTree();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(0); r.right = new TreeNode(0);
        System.out.println(sol.distributeCoins(r)); // 2
    }
}
"""),
        ("LC0987_VerticalOrderTraversal.java", "LC0987 Vertical Order Traversal of a Binary Tree", """import java.util.*;

/**
 * Problem: 987. Vertical Order Traversal of a Binary Tree
 * Difficulty: Hard
 * Category: Hash Table, Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * DFS collects (col, row, val) triples, sorts by (col, row, val), and buckets by column.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0987_VerticalOrderTraversal {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public List<List<Integer>> verticalTraversal(TreeNode root) {
        List<int[]> nodes = new ArrayList<>();
        dfs(root, 0, 0, nodes);
        nodes.sort((a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : (a[1] != b[1] ? Integer.compare(a[1], b[1]) : Integer.compare(a[2], b[2])));
        List<List<Integer>> res = new ArrayList<>();
        int prevCol = Integer.MIN_VALUE;
        for (int[] n : nodes) {
            if (n[0] != prevCol) { res.add(new ArrayList<>()); prevCol = n[0]; }
            res.get(res.size() - 1).add(n[2]);
        }
        return res;
    }

    private void dfs(TreeNode n, int r, int c, List<int[]> nodes) {
        if (n == null) return;
        nodes.add(new int[]{c, r, n.val});
        dfs(n.left, r + 1, c - 1, nodes);
        dfs(n.right, r + 1, c + 1, nodes);
    }

    public static void main(String[] args) {
        LC0987_VerticalOrderTraversal sol = new LC0987_VerticalOrderTraversal();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(9); r.right = new TreeNode(20);
        System.out.println(sol.verticalTraversal(r));
    }
}
"""),
        ("LC1448_CountGoodNodesInBinaryTree.java", "LC1448 Count Good Nodes in Binary Tree", """/**
 * Problem: 1448. Count Good Nodes in Binary Tree
 * Difficulty: Medium
 * Category: Tree, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Preorder DFS carries path maximum down recursively; increment count whenever node.val >= maxSoFar.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(H)
 */
public class LC1448_CountGoodNodesInBinaryTree {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }

    public int goodNodes(TreeNode root) {
        return dfs(root, Integer.MIN_VALUE);
    }

    private int dfs(TreeNode n, int maxSoFar) {
        if (n == null) return 0;
        int good = (n.val >= maxSoFar) ? 1 : 0;
        int nextMax = Math.max(maxSoFar, n.val);
        return good + dfs(n.left, nextMax) + dfs(n.right, nextMax);
    }

    public static void main(String[] args) {
        LC1448_CountGoodNodesInBinaryTree sol = new LC1448_CountGoodNodesInBinaryTree();
        TreeNode r = new TreeNode(3); r.left = new TreeNode(1); r.right = new TreeNode(4);
        System.out.println(sol.goodNodes(r)); // 2
    }
}
""")
    ]
}

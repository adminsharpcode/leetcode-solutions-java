/**
 * Problem: 116. Populating Next Right Pointers in Each Node
 * Difficulty: Medium
 * Category: Linked List, Tree, Depth-First Search, Breadth-First Search, Binary Tree
 *
 * Algorithm:
 * Level-by-level traversal using previously established next pointers in O(1) space.
 * Wire cur.left.next = cur.right and cur.right.next = cur.next.left.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0116_PopulatingNextRightPointers {

    public static class Node {
        int val;
        Node left, right, next;
        Node(int v) { val = v; }
    }

    public Node connect(Node root) {
        Node leftmost = root;
        while (leftmost != null && leftmost.left != null) {
            Node cur = leftmost;
            while (cur != null) {
                cur.left.next = cur.right;
                if (cur.next != null) cur.right.next = cur.next.left;
                cur = cur.next;
            }
            leftmost = leftmost.left;
        }
        return root;
    }

    public static void main(String[] args) {
        LC0116_PopulatingNextRightPointers sol = new LC0116_PopulatingNextRightPointers();
        Node root = new Node(1);
        root.left = new Node(2);
        root.right = new Node(3);
        sol.connect(root);
        System.out.println("2.next = " + root.left.next.val); // 3
    }
}

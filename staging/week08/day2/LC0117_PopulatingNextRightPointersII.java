/**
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

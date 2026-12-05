import java.util.*;

/**
 * Problem: 382. Linked List Random Node
 * Difficulty: Medium
 * Category: Linked List, Math, Reservoir Sampling, Randomized
 *
 * Algorithm:
 * Single-pass Reservoir Sampling picking node i with probability 1/i without measuring list length beforehand.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0382_LinkedListRandomNode {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }
    private final ListNode head;
    private final Random rand = new Random();

    public LC0382_LinkedListRandomNode(ListNode head) { this.head = head; }

    public int getRandom() {
        int chosen = 0, i = 1;
        for (ListNode c = head; c != null; c = c.next, i++) {
            if (rand.nextInt(i) == 0) chosen = c.val;
        }
        return chosen;
    }

    public static void main(String[] args) {
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(new LC0382_LinkedListRandomNode(a).getRandom());
    }
}

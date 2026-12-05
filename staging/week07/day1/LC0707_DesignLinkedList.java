/**
 * Problem: 707. Design Linked List
 * Difficulty: Medium
 * Category: Linked List, Design
 *
 * Algorithm:
 * Singly linked list with sentinel dummy head and tracked size for bounds-safe insert/delete/get.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0707_DesignLinkedList {
    private static class Node { int val; Node next; Node(int v){val=v;} }
    private final Node head = new Node(0);
    private int size = 0;

    public int get(int index) {
        if (index < 0 || index >= size) return -1;
        Node cur = head.next;
        for (int i = 0; i < index; i++) cur = cur.next;
        return cur.val;
    }

    public void addAtHead(int val) { addAtIndex(0, val); }
    public void addAtTail(int val) { addAtIndex(size, val); }

    public void addAtIndex(int index, int val) {
        if (index > size) return;
        index = Math.max(0, index);
        Node prev = head;
        for (int i = 0; i < index; i++) prev = prev.next;
        Node node = new Node(val);
        node.next = prev.next; prev.next = node;
        size++;
    }

    public void deleteAtIndex(int index) {
        if (index < 0 || index >= size) return;
        Node prev = head;
        for (int i = 0; i < index; i++) prev = prev.next;
        prev.next = prev.next.next;
        size--;
    }

    public static void main(String[] args) {
        LC0707_DesignLinkedList list = new LC0707_DesignLinkedList();
        list.addAtHead(1); list.addAtTail(3); list.addAtIndex(1, 2);
        System.out.println(list.get(1)); // 2
    }
}

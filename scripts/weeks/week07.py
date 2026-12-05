WEEK_NUM = 7
WEEK_THEME = "Linked Lists, Stacks & Monotonic Structures"

DAYS = {
    1: [
        ("LC0025_ReverseNodesInKGroup.java", "LC0025 Reverse Nodes in k-Group", """/**
 * Problem: 25. Reverse Nodes in k-Group
 * Difficulty: Hard
 * Category: Linked List, Recursion
 *
 * Algorithm:
 * Count k nodes ahead; if sufficient, reverse k nodes iteratively and reconnect tail to recursive next group.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0025_ReverseNodesInKGroup {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode reverseKGroup(ListNode head, int k) {
        ListNode dummy = new ListNode(0); dummy.next = head;
        ListNode prevGroup = dummy;
        while (true) {
            ListNode kth = prevGroup;
            for (int i = 0; i < k && kth != null; i++) kth = kth.next;
            if (kth == null) break;
            ListNode groupNext = kth.next, prev = groupNext, cur = prevGroup.next;
            while (cur != groupNext) {
                ListNode tmp = cur.next;
                cur.next = prev;
                prev = cur;
                cur = tmp;
            }
            ListNode oldHead = prevGroup.next;
            prevGroup.next = kth;
            prevGroup = oldHead;
        }
        return dummy.next;
    }

    public static void main(String[] args) {
        LC0025_ReverseNodesInKGroup sol = new LC0025_ReverseNodesInKGroup();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.reverseKGroup(a, 2).val); // 2
    }
}
"""),
        ("LC0147_InsertionSortList.java", "LC0147 Insertion Sort List", """/**
 * Problem: 147. Insertion Sort List
 * Difficulty: Medium
 * Category: Linked List, Sorting
 *
 * Algorithm:
 * Traverse original list inserting each node into its sorted position anchored at dummy head.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC0147_InsertionSortList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode insertionSortList(ListNode head) {
        ListNode dummy = new ListNode(0), cur = head;
        while (cur != null) {
            ListNode next = cur.next, prev = dummy;
            while (prev.next != null && prev.next.val < cur.val) prev = prev.next;
            cur.next = prev.next;
            prev.next = cur;
            cur = next;
        }
        return dummy.next;
    }

    public static void main(String[] args) {
        LC0147_InsertionSortList sol = new LC0147_InsertionSortList();
        ListNode a = new ListNode(4); a.next = new ListNode(2); a.next.next = new ListNode(1);
        System.out.println(sol.insertionSortList(a).val); // 1
    }
}
"""),
        ("LC0148_SortList.java", "LC0148 Sort List", """/**
 * Problem: 148. Sort List
 * Difficulty: Medium
 * Category: Linked List, Two Pointers, Divide and Conquer, Sorting, Merge Sort
 *
 * Algorithm:
 * Split list at midpoint via slow/fast pointers, sort halves recursively, and merge sorted lists.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(log N)
 */
public class LC0148_SortList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode sortList(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode slow = head, fast = head.next;
        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }
        ListNode mid = slow.next; slow.next = null;
        return merge(sortList(head), sortList(mid));
    }

    private ListNode merge(ListNode a, ListNode b) {
        ListNode d = new ListNode(0), tail = d;
        while (a != null && b != null) {
            if (a.val <= b.val) { tail.next = a; a = a.next; }
            else { tail.next = b; b = b.next; }
            tail = tail.next;
        }
        tail.next = (a != null) ? a : b;
        return d.next;
    }

    public static void main(String[] args) {
        LC0148_SortList sol = new LC0148_SortList();
        ListNode a = new ListNode(4); a.next = new ListNode(1); a.next.next = new ListNode(3);
        System.out.println(sol.sortList(a).val); // 1
    }
}
"""),
        ("LC0328_OddEvenLinkedList.java", "LC0328 Odd Even Linked List", """/**
 * Problem: 328. Odd Even Linked List
 * Difficulty: Medium
 * Category: Linked List
 *
 * Algorithm:
 * Maintain odd and even tail pointers rewiring alternating links in O(1) space, then append evenHead to odd tail.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0328_OddEvenLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode oddEvenList(ListNode head) {
        if (head == null) return null;
        ListNode odd = head, even = head.next, evenHead = even;
        while (even != null && even.next != null) {
            odd.next = even.next; odd = odd.next;
            even.next = odd.next; even = even.next;
        }
        odd.next = evenHead;
        return head;
    }

    public static void main(String[] args) {
        LC0328_OddEvenLinkedList sol = new LC0328_OddEvenLinkedList();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.oddEvenList(a).next.val); // 3
    }
}
"""),
        ("LC0445_AddTwoNumbersII.java", "LC0445 Add Two Numbers II", """import java.util.*;

/**
 * Problem: 445. Add Two Numbers II
 * Difficulty: Medium
 * Category: Linked List, Math, Stack
 *
 * Algorithm:
 * Push digits of both lists onto stacks to add from least significant digit backward without mutating input lists.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC0445_AddTwoNumbersII {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode addTwoNumbers(ListNode l1, ListNode l2) {
        Deque<Integer> s1 = new ArrayDeque<>(), s2 = new ArrayDeque<>();
        while (l1 != null) { s1.push(l1.val); l1 = l1.next; }
        while (l2 != null) { s2.push(l2.val); l2 = l2.next; }
        ListNode head = null; int carry = 0;
        while (!s1.isEmpty() || !s2.isEmpty() || carry > 0) {
            int sum = carry + (s1.isEmpty() ? 0 : s1.pop()) + (s2.isEmpty() ? 0 : s2.pop());
            ListNode node = new ListNode(sum % 10);
            node.next = head; head = node;
            carry = sum / 10;
        }
        return head;
    }

    public static void main(String[] args) {
        LC0445_AddTwoNumbersII sol = new LC0445_AddTwoNumbersII();
        ListNode a = new ListNode(7); a.next = new ListNode(2);
        ListNode b = new ListNode(8);
        System.out.println(sol.addTwoNumbers(a, b).val); // 8 (80)
    }
}
"""),
        ("LC0707_DesignLinkedList.java", "LC0707 Design Linked List", """/**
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
""")
    ],
    2: [
        ("LC0725_SplitLinkedListInParts.java", "LC0725 Split Linked List in Parts", """/**
 * Problem: 725. Split Linked List in Parts
 * Difficulty: Medium
 * Category: Linked List
 *
 * Algorithm:
 * Compute total length N; first N % k parts receive width N / k + 1 and remainder receive N / k.
 *
 * Time Complexity: O(N + K)
 * Space Complexity: O(K)
 */
public class LC0725_SplitLinkedListInParts {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode[] splitListToParts(ListNode head, int k) {
        int len = 0;
        for (ListNode c = head; c != null; c = c.next) len++;
        int base = len / k, extra = len % k;
        ListNode[] parts = new ListNode[k];
        ListNode cur = head;
        for (int i = 0; i < k && cur != null; i++) {
            parts[i] = cur;
            int width = base + (i < extra ? 1 : 0);
            for (int j = 1; j < width; j++) cur = cur.next;
            ListNode next = cur.next;
            cur.next = null;
            cur = next;
        }
        return parts;
    }

    public static void main(String[] args) {
        LC0725_SplitLinkedListInParts sol = new LC0725_SplitLinkedListInParts();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.splitListToParts(a, 5).length); // 5
    }
}
"""),
        ("LC0876_MiddleOfTheLinkedList.java", "LC0876 Middle of the Linked List", """/**
 * Problem: 876. Middle of the Linked List
 * Difficulty: Easy
 * Category: Linked List, Two Pointers
 *
 * Algorithm:
 * Fast/slow pointers advancing fast twice per slow step; slow stops at second middle on even lengths.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0876_MiddleOfTheLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode middleNode(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }
        return slow;
    }

    public static void main(String[] args) {
        LC0876_MiddleOfTheLinkedList sol = new LC0876_MiddleOfTheLinkedList();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.middleNode(a).val); // 2
    }
}
"""),
        ("LC1019_NextGreaterNodeInLinkedList.java", "LC1019 Next Greater Node In Linked List", """import java.util.*;

/**
 * Problem: 1019. Next Greater Node In Linked List
 * Difficulty: Medium
 * Category: Array, Linked List, Stack, Monotonic Stack
 *
 * Algorithm:
 * Materialize node values into list and resolve next larger element per index via monotonic decreasing stack.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1019_NextGreaterNodeInLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public int[] nextLargerNodes(ListNode head) {
        List<Integer> vals = new ArrayList<>();
        for (ListNode c = head; c != null; c = c.next) vals.add(c.val);
        int[] res = new int[vals.size()];
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < vals.size(); i++) {
            while (!st.isEmpty() && vals.get(st.peek()) < vals.get(i)) res[st.pop()] = vals.get(i);
            st.push(i);
        }
        return res;
    }

    public static void main(String[] args) {
        LC1019_NextGreaterNodeInLinkedList sol = new LC1019_NextGreaterNodeInLinkedList();
        ListNode a = new ListNode(2); a.next = new ListNode(1); a.next.next = new ListNode(5);
        System.out.println(Arrays.toString(sol.nextLargerNodes(a))); // [5, 5, 0]
    }
}
"""),
        ("LC1290_ConvertBinaryLinkedList.java", "LC1290 Convert Binary Number in a Linked List to Integer", """/**
 * Problem: 1290. Convert Binary Number in a Linked List to Integer
 * Difficulty: Easy
 * Category: Linked List, Math
 *
 * Algorithm:
 * Shift accumulator left by 1 bit and OR node.val across each node.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1290_ConvertBinaryLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public int getDecimalValue(ListNode head) {
        int val = 0;
        for (ListNode c = head; c != null; c = c.next) val = (val << 1) | c.val;
        return val;
    }

    public static void main(String[] args) {
        LC1290_ConvertBinaryLinkedList sol = new LC1290_ConvertBinaryLinkedList();
        ListNode a = new ListNode(1); a.next = new ListNode(0); a.next.next = new ListNode(1);
        System.out.println(sol.getDecimalValue(a)); // 5
    }
}
"""),
        ("LC1721_SwappingNodesInLinkedList.java", "LC1721 Swapping Nodes in a Linked List", """/**
 * Problem: 1721. Swapping Nodes in a Linked List
 * Difficulty: Medium
 * Category: Linked List, Two Pointers
 *
 * Algorithm:
 * Advance front pointer k-1 steps, then walk right and second pointers simultaneously until right hits tail.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1721_SwappingNodesInLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode swapNodes(ListNode head, int k) {
        ListNode first = head, right = head, second = head;
        for (int i = 1; i < k; i++) { first = first.next; right = right.next; }
        while (right.next != null) { right = right.next; second = second.next; }
        int tmp = first.val; first.val = second.val; second.val = tmp;
        return head;
    }

    public static void main(String[] args) {
        LC1721_SwappingNodesInLinkedList sol = new LC1721_SwappingNodesInLinkedList();
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(sol.swapNodes(a, 1).val); // 3
    }
}
"""),
        ("LC2095_DeleteMiddleNode.java", "LC2095 Delete the Middle Node of a Linked List", """/**
 * Problem: 2095. Delete the Middle Node of a Linked List
 * Difficulty: Medium
 * Category: Linked List, Two Pointers
 *
 * Algorithm:
 * Advance fast pointer by 2 extra steps initially so slow stops strictly before the middle node.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC2095_DeleteMiddleNode {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode deleteMiddle(ListNode head) {
        if (head == null || head.next == null) return null;
        ListNode slow = head, fast = head.next.next;
        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }
        slow.next = slow.next.next;
        return head;
    }

    public static void main(String[] args) {
        LC2095_DeleteMiddleNode sol = new LC2095_DeleteMiddleNode();
        ListNode a = new ListNode(1); a.next = new ListNode(3); a.next.next = new ListNode(4);
        System.out.println(sol.deleteMiddle(a).next.val); // 4
    }
}
""")
    ],
    3: [
        ("LC2130_MaxTwinSumLinkedList.java", "LC2130 Maximum Twin Sum of a Linked List", """/**
 * Problem: 2130. Maximum Twin Sum of a Linked List
 * Difficulty: Medium
 * Category: Linked List, Two Pointers, Stack
 *
 * Algorithm:
 * Find middle via slow/fast, reverse second half in-place, and scan mirrored pairs simultaneously.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC2130_MaxTwinSumLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public int pairSum(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }
        ListNode prev = null, cur = slow;
        while (cur != null) { ListNode next = cur.next; cur.next = prev; prev = cur; cur = next; }
        int best = 0;
        while (prev != null) {
            best = Math.max(best, head.val + prev.val);
            head = head.next; prev = prev.next;
        }
        return best;
    }

    public static void main(String[] args) {
        LC2130_MaxTwinSumLinkedList sol = new LC2130_MaxTwinSumLinkedList();
        ListNode a = new ListNode(5); a.next = new ListNode(4); a.next.next = new ListNode(2); a.next.next.next = new ListNode(1);
        System.out.println(sol.pairSum(a)); // 6
    }
}
"""),
        ("LC2487_RemoveNodesFromLinkedList.java", "LC2487 Remove Nodes From Linked List", """/**
 * Problem: 2487. Remove Nodes From Linked List
 * Difficulty: Medium
 * Category: Linked List, Stack, Recursion, Monotonic Stack
 *
 * Algorithm:
 * Reverse list, filter nodes strictly below running suffix maximum in one pass, then reverse back.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC2487_RemoveNodesFromLinkedList {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }

    public ListNode removeNodes(ListNode head) {
        head = reverse(head);
        int maxVal = head.val;
        ListNode cur = head;
        while (cur.next != null) {
            if (cur.next.val < maxVal) cur.next = cur.next.next;
            else { cur = cur.next; maxVal = cur.val; }
        }
        return reverse(head);
    }

    private ListNode reverse(ListNode h) {
        ListNode prev = null;
        while (h != null) { ListNode n = h.next; h.next = prev; prev = h; h = n; }
        return prev;
    }

    public static void main(String[] args) {
        LC2487_RemoveNodesFromLinkedList sol = new LC2487_RemoveNodesFromLinkedList();
        ListNode a = new ListNode(5); a.next = new ListNode(2); a.next.next = new ListNode(13);
        System.out.println(sol.removeNodes(a).val); // 13
    }
}
"""),
        ("LC0071_SimplifyPath.java", "LC0071 Simplify Path", """import java.util.*;

/**
 * Problem: 71. Simplify Path
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Split by '/', skip empty and '.', pop stack on '..', and rejoin canonical directory segments.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0071_SimplifyPath {
    public String simplifyPath(String path) {
        Deque<String> st = new ArrayDeque<>();
        for (String seg : path.split("/")) {
            if (seg.equals("..")) { if (!st.isEmpty()) st.pollLast(); }
            else if (!seg.isEmpty() && !seg.equals(".")) st.offerLast(seg);
        }
        return "/" + String.join("/", st);
    }

    public static void main(String[] args) {
        LC0071_SimplifyPath sol = new LC0071_SimplifyPath();
        System.out.println(sol.simplifyPath("/a/./b/../../c/")); // /c
    }
}
"""),
        ("LC0224_BasicCalculator.java", "LC0224 Basic Calculator", """import java.util.*;

/**
 * Problem: 224. Basic Calculator
 * Difficulty: Hard
 * Category: Math, String, Stack, Recursion
 *
 * Algorithm:
 * Track running result and sign; push both on '(' and restore/combine on ')' with nested expression evaluation.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0224_BasicCalculator {
    public int calculate(String s) {
        Deque<Integer> st = new ArrayDeque<>();
        int res = 0, num = 0, sign = 1;
        for (char c : s.toCharArray()) {
            if (Character.isDigit(c)) num = num * 10 + (c - '0');
            else if (c == '+') { res += sign * num; num = 0; sign = 1; }
            else if (c == '-') { res += sign * num; num = 0; sign = -1; }
            else if (c == '(') { st.push(res); st.push(sign); res = 0; sign = 1; }
            else if (c == ')') { res += sign * num; num = 0; res *= st.pop(); res += st.pop(); }
        }
        return res + sign * num;
    }

    public static void main(String[] args) {
        LC0224_BasicCalculator sol = new LC0224_BasicCalculator();
        System.out.println(sol.calculate("(1+(4+5+2)-3)+(6+8)")); // 23
    }
}
"""),
        ("LC0227_BasicCalculatorII.java", "LC0227 Basic Calculator II", """/**
 * Problem: 227. Basic Calculator II
 * Difficulty: Medium
 * Category: Math, String, Stack
 *
 * Algorithm:
 * O(1)-space evaluation keeping running total plus last deferred term for immediate '*' and '/' precedence.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0227_BasicCalculatorII {
    public int calculate(String s) {
        int res = 0, last = 0, num = 0; char op = '+';
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (Character.isDigit(c)) num = num * 10 + (c - '0');
            if ((!Character.isDigit(c) && c != ' ') || i == s.length() - 1) {
                if (op == '+') { res += last; last = num; }
                else if (op == '-') { res += last; last = -num; }
                else if (op == '*') last *= num;
                else if (op == '/') last /= num;
                op = c; num = 0;
            }
        }
        return res + last;
    }

    public static void main(String[] args) {
        LC0227_BasicCalculatorII sol = new LC0227_BasicCalculatorII();
        System.out.println(sol.calculate("3+2*2")); // 7
    }
}
"""),
        ("LC0341_FlattenNestedListIterator.java", "LC0341 Flatten Nested List Iterator", """import java.util.*;

/**
 * Problem: 341. Flatten Nested List Iterator
 * Difficulty: Medium
 * Category: Stack, Tree, Depth-First Search, Design, Queue
 *
 * Algorithm:
 * Explicit stack unpacking NestedInteger lists lazily on hasNext() until an integer sits on top.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(D)
 */
public class LC0341_FlattenNestedListIterator implements Iterator<Integer> {
    public interface NestedInteger {
        boolean isInteger();
        Integer getInteger();
        List<NestedInteger> getList();
    }

    private final Deque<NestedInteger> st = new ArrayDeque<>();

    public LC0341_FlattenNestedListIterator(List<NestedInteger> nestedList) {
        for (int i = nestedList.size() - 1; i >= 0; i--) st.push(nestedList.get(i));
    }

    @Override
    public Integer next() { return st.pop().getInteger(); }

    @Override
    public boolean hasNext() {
        while (!st.isEmpty()) {
            NestedInteger top = st.peek();
            if (top.isInteger()) return true;
            st.pop();
            List<NestedInteger> sub = top.getList();
            for (int i = sub.size() - 1; i >= 0; i--) st.push(sub.get(i));
        }
        return false;
    }

    public static void main(String[] args) {
        LC0341_FlattenNestedListIterator it = new LC0341_FlattenNestedListIterator(Collections.emptyList());
        System.out.println(it.hasNext()); // false
    }
}
""")
    ],
    4: [
        ("LC0402_RemoveKDigits.java", "LC0402 Remove K Digits", """import java.util.*;

/**
 * Problem: 402. Remove K Digits
 * Difficulty: Medium
 * Category: String, Stack, Greedy, Monotonic Stack
 *
 * Algorithm:
 * Monotonic increasing digit stack dropping larger preceding digits up to k times, then strip leading zeros.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0402_RemoveKDigits {
    public String removeKdigits(String num, int k) {
        StringBuilder st = new StringBuilder();
        for (char d : num.toCharArray()) {
            while (k > 0 && st.length() > 0 && st.charAt(st.length() - 1) > d) {
                st.deleteCharAt(st.length() - 1);
                k--;
            }
            if (st.length() > 0 || d != '0') st.append(d);
        }
        while (k > 0 && st.length() > 0) { st.deleteCharAt(st.length() - 1); k--; }
        return st.length() == 0 ? "0" : st.toString();
    }

    public static void main(String[] args) {
        LC0402_RemoveKDigits sol = new LC0402_RemoveKDigits();
        System.out.println(sol.removeKdigits("1432219", 3)); // 1219
    }
}
"""),
        ("LC0456_132Pattern.java", "LC0456 132 Pattern", """import java.util.*;

/**
 * Problem: 456. 132 Pattern
 * Difficulty: Medium
 * Category: Array, Binary Search, Stack, Monotonic Stack
 *
 * Algorithm:
 * Scan right-to-left maintaining monotonic decreasing stack for nums[j] and maximizing popped second element nums[k].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0456_132Pattern {
    public boolean find132pattern(int[] nums) {
        Deque<Integer> st = new ArrayDeque<>();
        int third = Integer.MIN_VALUE;
        for (int i = nums.length - 1; i >= 0; i--) {
            if (nums[i] < third) return true;
            while (!st.isEmpty() && nums[i] > st.peek()) third = st.pop();
            st.push(nums[i]);
        }
        return false;
    }

    public static void main(String[] args) {
        LC0456_132Pattern sol = new LC0456_132Pattern();
        System.out.println(sol.find132pattern(new int[]{3, 1, 4, 2})); // true
    }
}
"""),
        ("LC0622_DesignCircularQueue.java", "LC0622 Design Circular Queue", """/**
 * Problem: 622. Design Circular Queue
 * Difficulty: Medium
 * Category: Array, Linked List, Design, Queue
 *
 * Algorithm:
 * Fixed-capacity ring buffer tracking head index and current element count.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(K)
 */
public class LC0622_DesignCircularQueue {
    private final int[] buf;
    private int head = 0, count = 0;

    public LC0622_DesignCircularQueue(int k) { buf = new int[k]; }

    public boolean enQueue(int value) {
        if (isFull()) return false;
        buf[(head + count) % buf.length] = value;
        count++;
        return true;
    }

    public boolean deQueue() {
        if (isEmpty()) return false;
        head = (head + 1) % buf.length;
        count--;
        return true;
    }

    public int Front() { return isEmpty() ? -1 : buf[head]; }
    public int Rear() { return isEmpty() ? -1 : buf[(head + count - 1) % buf.length]; }
    public boolean isEmpty() { return count == 0; }
    public boolean isFull() { return count == buf.length; }

    public static void main(String[] args) {
        LC0622_DesignCircularQueue q = new LC0622_DesignCircularQueue(3);
        q.enQueue(1); q.enQueue(2);
        System.out.println(q.Rear()); // 2
    }
}
"""),
        ("LC0641_DesignCircularDeque.java", "LC0641 Design Circular Deque", """/**
 * Problem: 641. Design Circular Deque
 * Difficulty: Medium
 * Category: Array, Linked List, Design, Queue
 *
 * Algorithm:
 * Modular front and rear index ring buffer with explicit capacity tracking.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(K)
 */
public class LC0641_DesignCircularDeque {
    private final int[] buf;
    private int head = 0, count = 0;

    public LC0641_DesignCircularDeque(int k) { buf = new int[k]; }

    public boolean insertFront(int value) {
        if (isFull()) return false;
        head = (head - 1 + buf.length) % buf.length;
        buf[head] = value; count++; return true;
    }

    public boolean insertLast(int value) {
        if (isFull()) return false;
        buf[(head + count) % buf.length] = value; count++; return true;
    }

    public boolean deleteFront() {
        if (isEmpty()) return false;
        head = (head + 1) % buf.length; count--; return true;
    }

    public boolean deleteLast() {
        if (isEmpty()) return false;
        count--; return true;
    }

    public int getFront() { return isEmpty() ? -1 : buf[head]; }
    public int getRear() { return isEmpty() ? -1 : buf[(head + count - 1) % buf.length]; }
    public boolean isEmpty() { return count == 0; }
    public boolean isFull() { return count == buf.length; }

    public static void main(String[] args) {
        LC0641_DesignCircularDeque dq = new LC0641_DesignCircularDeque(3);
        dq.insertLast(1); dq.insertFront(2);
        System.out.println(dq.getFront()); // 2
    }
}
"""),
        ("LC0682_BaseballGame.java", "LC0682 Baseball Game", """import java.util.*;

/**
 * Problem: 682. Baseball Game
 * Difficulty: Easy
 * Category: Array, Stack, Simulation
 *
 * Algorithm:
 * Simulate score stack handling '+', 'D', 'C', and integer rounds sequentially.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0682_BaseballGame {
    public int calPoints(String[] operations) {
        List<Integer> st = new ArrayList<>();
        for (String op : operations) {
            int sz = st.size();
            if (op.equals("+")) st.add(st.get(sz - 1) + st.get(sz - 2));
            else if (op.equals("D")) st.add(st.get(sz - 1) * 2);
            else if (op.equals("C")) st.remove(sz - 1);
            else st.add(Integer.parseInt(op));
        }
        int sum = 0;
        for (int s : st) sum += s;
        return sum;
    }

    public static void main(String[] args) {
        LC0682_BaseballGame sol = new LC0682_BaseballGame();
        System.out.println(sol.calPoints(new String[]{"5","2","C","D","+"})); // 30
    }
}
"""),
        ("LC0735_AsteroidCollision.java", "LC0735 Asteroid Collision", """import java.util.*;

/**
 * Problem: 735. Asteroid Collision
 * Difficulty: Medium
 * Category: Array, Stack, Simulation
 *
 * Algorithm:
 * Stack resolves left-moving negative asteroids colliding against positive top elements.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0735_AsteroidCollision {
    public int[] asteroidCollision(int[] asteroids) {
        Deque<Integer> st = new ArrayDeque<>();
        for (int ast : asteroids) {
            boolean alive = true;
            while (alive && ast < 0 && !st.isEmpty() && st.peekLast() > 0) {
                int top = st.peekLast();
                if (top < -ast) st.pollLast();
                else if (top == -ast) { st.pollLast(); alive = false; }
                else alive = false;
            }
            if (alive) st.offerLast(ast);
        }
        int[] out = new int[st.size()];
        int i = 0;
        for (int v : st) out[i++] = v;
        return out;
    }

    public static void main(String[] args) {
        LC0735_AsteroidCollision sol = new LC0735_AsteroidCollision();
        System.out.println(Arrays.toString(sol.asteroidCollision(new int[]{5, 10, -5}))); // [5, 10]
    }
}
""")
    ],
    5: [
        ("LC0853_CarFleet.java", "LC0853 Car Fleet", """import java.util.*;

/**
 * Problem: 853. Car Fleet
 * Difficulty: Medium
 * Category: Array, Stack, Sorting, Monotonic Stack
 *
 * Algorithm:
 * Sort cars by starting position descending; a car forms a new fleet iff arrival time exceeds trailing fleet's max time.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0853_CarFleet {
    public int carFleet(int target, int[] position, int[] speed) {
        int n = position.length;
        double[][] cars = new double[n][2];
        for (int i = 0; i < n; i++) cars[i] = new double[]{position[i], (double) (target - position[i]) / speed[i]};
        Arrays.sort(cars, (a, b) -> Double.compare(b[0], a[0]));
        int fleets = 0; double maxTime = 0;
        for (double[] car : cars) {
            if (car[1] > maxTime) { fleets++; maxTime = car[1]; }
        }
        return fleets;
    }

    public static void main(String[] args) {
        LC0853_CarFleet sol = new LC0853_CarFleet();
        System.out.println(sol.carFleet(12, new int[]{10,8,0,5,3}, new int[]{2,4,1,1,3})); // 3
    }
}
"""),
        ("LC0856_ScoreOfParentheses.java", "LC0856 Score of Parentheses", """/**
 * Problem: 856. Score of Parentheses
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Count nesting depth; each leaf pair "()" contributes 2^(depth) directly to total score in O(1) space.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0856_ScoreOfParentheses {
    public int scoreOfParentheses(String s) {
        int score = 0, depth = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(') depth++;
            else {
                depth--;
                if (s.charAt(i - 1) == '(') score += 1 << depth;
            }
        }
        return score;
    }

    public static void main(String[] args) {
        LC0856_ScoreOfParentheses sol = new LC0856_ScoreOfParentheses();
        System.out.println(sol.scoreOfParentheses("(()(()))")); // 6
    }
}
"""),
        ("LC0901_OnlineStockSpan.java", "LC0901 Online Stock Span", """import java.util.*;

/**
 * Problem: 901. Online Stock Span
 * Difficulty: Medium
 * Category: Stack, Design, Monotonic Stack, Data Stream
 *
 * Algorithm:
 * Monotonic decreasing stack merging popped price pairs [price, span] directly into current span.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0901_OnlineStockSpan {
    private final Deque<int[]> st = new ArrayDeque<>();

    public int next(int price) {
        int span = 1;
        while (!st.isEmpty() && st.peek()[0] <= price) span += st.pop()[1];
        st.push(new int[]{price, span});
        return span;
    }

    public static void main(String[] args) {
        LC0901_OnlineStockSpan sp = new LC0901_OnlineStockSpan();
        System.out.println(sp.next(100) + "," + sp.next(80) + "," + sp.next(70) + "," + sp.next(75));
    }
}
"""),
        ("LC0907_SumOfSubarrayMinimums.java", "LC0907 Sum of Subarray Minimums", """import java.util.*;

/**
 * Problem: 907. Sum of Subarray Minimums
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Stack, Monotonic Stack
 *
 * Algorithm:
 * Monotonic increasing index stack calculates left and right span boundaries per element avoiding duplicate ties.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0907_SumOfSubarrayMinimums {
    public int sumSubarrayMins(int[] arr) {
        long mod = 1_000_000_007L, sum = 0;
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i <= arr.length; i++) {
            int cur = (i == arr.length) ? 0 : arr[i];
            while (!st.isEmpty() && arr[st.peek()] >= cur) {
                int mid = st.pop();
                int left = st.isEmpty() ? -1 : st.peek();
                sum = (sum + (long) arr[mid] * (mid - left) * (i - mid)) % mod;
            }
            st.push(i);
        }
        return (int) sum;
    }

    public static void main(String[] args) {
        LC0907_SumOfSubarrayMinimums sol = new LC0907_SumOfSubarrayMinimums();
        System.out.println(sol.sumSubarrayMins(new int[]{3, 1, 2, 4})); // 17
    }
}
"""),
        ("LC0921_MinAddValidParentheses.java", "LC0921 Minimum Add to Make Parentheses Valid", """/**
 * Problem: 921. Minimum Add to Make Parentheses Valid
 * Difficulty: Medium
 * Category: String, Stack, Greedy
 *
 * Algorithm:
 * Track unmatched '(' count and unmatched ')' additions needed in O(1) space.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0921_MinAddValidParentheses {
    public int minAddToMakeValid(String s) {
        int open = 0, add = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') open++;
            else if (open > 0) open--;
            else add++;
        }
        return open + add;
    }

    public static void main(String[] args) {
        LC0921_MinAddValidParentheses sol = new LC0921_MinAddValidParentheses();
        System.out.println(sol.minAddToMakeValid("(((")); // 3
    }
}
"""),
        ("LC0946_ValidateStackSequences.java", "LC0946 Validate Stack Sequences", """import java.util.*;

/**
 * Problem: 946. Validate Stack Sequences
 * Difficulty: Medium
 * Category: Array, Stack, Simulation
 *
 * Algorithm:
 * Simulate pushes sequentially, popping whenever stack top equals next target element in popped.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0946_ValidateStackSequences {
    public boolean validateStackSequences(int[] pushed, int[] popped) {
        Deque<Integer> st = new ArrayDeque<>();
        int j = 0;
        for (int x : pushed) {
            st.push(x);
            while (!st.isEmpty() && st.peek() == popped[j]) { st.pop(); j++; }
        }
        return st.isEmpty();
    }

    public static void main(String[] args) {
        LC0946_ValidateStackSequences sol = new LC0946_ValidateStackSequences();
        System.out.println(sol.validateStackSequences(new int[]{1,2,3,4,5}, new int[]{4,5,3,2,1})); // true
    }
}
""")
    ],
    6: [
        ("LC1021_RemoveOutermostParentheses.java", "LC1021 Remove Outermost Parentheses", """/**
 * Problem: 1021. Remove Outermost Parentheses
 * Difficulty: Easy
 * Category: String, Stack
 *
 * Algorithm:
 * Track balance depth; append '(' only when prior depth > 0 and ')' only when remaining depth > 0.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1021_RemoveOutermostParentheses {
    public String removeOuterParentheses(String s) {
        StringBuilder sb = new StringBuilder();
        int open = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') { if (open++ > 0) sb.append(c); }
            else { if (--open > 0) sb.append(c); }
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1021_RemoveOutermostParentheses sol = new LC1021_RemoveOutermostParentheses();
        System.out.println(sol.removeOuterParentheses("(()())(())")); // ()()()
    }
}
"""),
        ("LC1190_ReverseSubstringsParentheses.java", "LC1190 Reverse Substrings Between Each Pair of Parentheses", """import java.util.*;

/**
 * Problem: 1190. Reverse Substrings Between Each Pair of Parentheses
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Stack stores outer StringBuilders; on ')', reverse current buffer and append onto outer buffer.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1190_ReverseSubstringsParentheses {
    public String reverseParentheses(String s) {
        Deque<StringBuilder> st = new ArrayDeque<>();
        StringBuilder cur = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (c == '(') { st.push(cur); cur = new StringBuilder(); }
            else if (c == ')') { cur = st.pop().append(cur.reverse()); }
            else cur.append(c);
        }
        return cur.toString();
    }

    public static void main(String[] args) {
        LC1190_ReverseSubstringsParentheses sol = new LC1190_ReverseSubstringsParentheses();
        System.out.println(sol.reverseParentheses("(u(love)i)")); // iloveu
    }
}
"""),
        ("LC1249_MinRemoveValidParentheses.java", "LC1249 Minimum Remove to Make Valid Parentheses", """import java.util.*;

/**
 * Problem: 1249. Minimum Remove to Make Valid Parentheses
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Stack records unmatched '(' indices; mark unmatched ')' and leftover '(' with placeholder '*' before compacting.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1249_MinRemoveValidParentheses {
    public String minRemoveToMakeValid(String s) {
        char[] arr = s.toCharArray();
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == '(') st.push(i);
            else if (arr[i] == ')') {
                if (!st.isEmpty()) st.pop();
                else arr[i] = '*';
            }
        }
        while (!st.isEmpty()) arr[st.pop()] = '*';
        StringBuilder sb = new StringBuilder();
        for (char c : arr) if (c != '*') sb.append(c);
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1249_MinRemoveValidParentheses sol = new LC1249_MinRemoveValidParentheses();
        System.out.println(sol.minRemoveToMakeValid("lee(t(c)o)de)")); // lee(t(c)o)de
    }
}
"""),
        ("LC1381_StackWithIncrementOperation.java", "LC1381 Design a Stack With Increment Operation", """/**
 * Problem: 1381. Design a Stack With Increment Operation
 * Difficulty: Medium
 * Category: Array, Stack, Design
 *
 * Algorithm:
 * Lazy prefix-increment propagation array gives O(1) push, O(1) pop, and O(1) increment.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC1381_StackWithIncrementOperation {
    private final int[] stack, inc;
    private int top = -1;

    public LC1381_StackWithIncrementOperation(int maxSize) {
        stack = new int[maxSize]; inc = new int[maxSize];
    }

    public void push(int x) {
        if (top + 1 < stack.length) stack[++top] = x;
    }

    public int pop() {
        if (top < 0) return -1;
        int val = stack[top] + inc[top];
        if (top > 0) inc[top - 1] += inc[top];
        inc[top--] = 0;
        return val;
    }

    public void increment(int k, int val) {
        int idx = Math.min(k - 1, top);
        if (idx >= 0) inc[idx] += val;
    }

    public static void main(String[] args) {
        LC1381_StackWithIncrementOperation cs = new LC1381_StackWithIncrementOperation(3);
        cs.push(1); cs.push(2); cs.increment(2, 100);
        System.out.println(cs.pop()); // 102
    }
}
"""),
        ("LC1441_BuildArrayWithStackOps.java", "LC1441 Build an Array With Stack Operations", """import java.util.*;

/**
 * Problem: 1441. Build an Array With Stack Operations
 * Difficulty: Medium
 * Category: Array, Stack, Simulation
 *
 * Algorithm:
 * Stream numbers 1..target[last], pushing each value and immediately popping values absent from target.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1441_BuildArrayWithStackOps {
    public List<String> buildArray(int[] target, int n) {
        List<String> ops = new ArrayList<>();
        int cur = 1;
        for (int t : target) {
            while (cur < t) { ops.add("Push"); ops.add("Pop"); cur++; }
            ops.add("Push");
            cur++;
        }
        return ops;
    }

    public static void main(String[] args) {
        LC1441_BuildArrayWithStackOps sol = new LC1441_BuildArrayWithStackOps();
        System.out.println(sol.buildArray(new int[]{1, 3}, 3));
    }
}
"""),
        ("LC1544_MakeTheStringGreat.java", "LC1544 Make The String Great", """/**
 * Problem: 1544. Make The String Great
 * Difficulty: Easy
 * Category: String, Stack
 *
 * Algorithm:
 * Cancel adjacent characters differing by ASCII case offset 32 using a StringBuilder stack.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1544_MakeTheStringGreat {
    public String makeGood(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            int len = sb.length();
            if (len > 0 && Math.abs(sb.charAt(len - 1) - c) == 32) sb.deleteCharAt(len - 1);
            else sb.append(c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1544_MakeTheStringGreat sol = new LC1544_MakeTheStringGreat();
        System.out.println(sol.makeGood("leEeetcode")); // leetcode
    }
}
""")
    ],
    7: [
        ("LC1614_MaxNestingDepthParentheses.java", "LC1614 Maximum Nesting Depth of the Parentheses", """/**
 * Problem: 1614. Maximum Nesting Depth of the Parentheses
 * Difficulty: Easy
 * Category: String, Stack
 *
 * Algorithm:
 * Maintain active parenthesis nesting counter recording peak depth.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1614_MaxNestingDepthParentheses {
    public int maxDepth(String s) {
        int cur = 0, best = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') best = Math.max(best, ++cur);
            else if (c == ')') cur--;
        }
        return best;
    }

    public static void main(String[] args) {
        LC1614_MaxNestingDepthParentheses sol = new LC1614_MaxNestingDepthParentheses();
        System.out.println(sol.maxDepth("(1+(2*3)+((8)/4))+1")); // 3
    }
}
"""),
        ("LC1700_StudentsUnableToEatLunch.java", "LC1700 Number of Students Unable to Eat Lunch", """/**
 * Problem: 1700. Number of Students Unable to Eat Lunch
 * Difficulty: Easy
 * Category: Array, Stack, Queue, Simulation
 *
 * Algorithm:
 * Count student preferences [0, 1]; halt as soon as the top sandwich has zero remaining takers.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1700_StudentsUnableToEatLunch {
    public int countStudents(int[] students, int[] sandwiches) {
        int[] cnt = new int[2];
        for (int s : students) cnt[s]++;
        for (int sw : sandwiches) {
            if (cnt[sw] == 0) return cnt[0] + cnt[1];
            cnt[sw]--;
        }
        return 0;
    }

    public static void main(String[] args) {
        LC1700_StudentsUnableToEatLunch sol = new LC1700_StudentsUnableToEatLunch();
        System.out.println(sol.countStudents(new int[]{1,1,0,0}, new int[]{0,1,0,1})); // 0
    }
}
"""),
        ("LC1823_WinnerOfCircularGame.java", "LC1823 Find the Winner of the Circular Game", """/**
 * Problem: 1823. Find the Winner of the Circular Game
 * Difficulty: Medium
 * Category: Array, Math, Recursion, Queue, Simulation
 *
 * Algorithm:
 * Bottom-up Josephus recurrence win = (win + k) % i converting 0-indexed winner back to 1-indexed.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1823_WinnerOfCircularGame {
    public int findTheWinner(int n, int k) {
        int win = 0;
        for (int i = 2; i <= n; i++) win = (win + k) % i;
        return win + 1;
    }

    public static void main(String[] args) {
        LC1823_WinnerOfCircularGame sol = new LC1823_WinnerOfCircularGame();
        System.out.println(sol.findTheWinner(5, 2)); // 3
    }
}
"""),
        ("LC1963_MinSwapsBalancedString.java", "LC1963 Minimum Number of Swaps to Make the String Balanced", """/**
 * Problem: 1963. Minimum Number of Swaps to Make the String Balanced
 * Difficulty: Medium
 * Category: Two Pointers, String, Stack, Greedy
 *
 * Algorithm:
 * Track unmatched closing brackets; each optimal swap resolves up to two unmatched pairs: (maxUnmatched + 1) / 2.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1963_MinSwapsBalancedString {
    public int minSwaps(String s) {
        int open = 0, unmatched = 0;
        for (char c : s.toCharArray()) {
            if (c == '[') open++;
            else if (open > 0) open--;
            else unmatched++;
        }
        return (unmatched + 1) / 2;
    }

    public static void main(String[] args) {
        LC1963_MinSwapsBalancedString sol = new LC1963_MinSwapsBalancedString();
        System.out.println(sol.minSwaps("]]][[[")); // 2
    }
}
"""),
        ("LC2104_SumOfSubarrayRanges.java", "LC2104 Sum of Subarray Ranges", """import java.util.*;

/**
 * Problem: 2104. Sum of Subarray Ranges
 * Difficulty: Medium
 * Category: Array, Stack, Monotonic Stack
 *
 * Algorithm:
 * Sum of (max - min) across all subarrays equals sum(subarray maxes) - sum(subarray mins) via monotonic stacks.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC2104_SumOfSubarrayRanges {
    public long subArrayRanges(int[] nums) {
        return sumContrib(nums, true) - sumContrib(nums, false);
    }

    private long sumContrib(int[] nums, boolean findMax) {
        long res = 0;
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i <= nums.length; i++) {
            while (!st.isEmpty() && (i == nums.length || (findMax ? nums[st.peek()] <= nums[i] : nums[st.peek()] >= nums[i]))) {
                int mid = st.pop(), left = st.isEmpty() ? -1 : st.peek();
                res += (long) nums[mid] * (mid - left) * (i - mid);
            }
            st.push(i);
        }
        return res;
    }

    public static void main(String[] args) {
        LC2104_SumOfSubarrayRanges sol = new LC2104_SumOfSubarrayRanges();
        System.out.println(sol.subArrayRanges(new int[]{1, 2, 3})); // 4
    }
}
"""),
        ("LC2390_RemovingStarsFromAString.java", "LC2390 Removing Stars From a String", """/**
 * Problem: 2390. Removing Stars From a String
 * Difficulty: Medium
 * Category: String, Stack, Simulation
 *
 * Algorithm:
 * StringBuilder stack pushing non-star characters and deleting trailing character on '*'.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC2390_RemovingStarsFromAString {
    public String removeStars(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (c == '*') sb.deleteCharAt(sb.length() - 1);
            else sb.append(c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC2390_RemovingStarsFromAString sol = new LC2390_RemovingStarsFromAString();
        System.out.println(sol.removeStars("leet**cod*e")); // lecoe
    }
}
""")
    ]
}

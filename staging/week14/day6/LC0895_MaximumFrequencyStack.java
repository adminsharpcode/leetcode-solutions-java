import java.util.*;

/**
 * Problem: 895. Maximum Frequency Stack
 * Difficulty: Hard
 * Category: Hash Table, Stack, Design, Ordered Set
 *
 * Algorithm:
 * Maintain frequency map and frequency->stack map popping from maxFreq stack in strict O(1) time.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0895_MaximumFrequencyStack {
    private final Map<Integer, Integer> freq = new HashMap<>();
    private final Map<Integer, Deque<Integer>> group = new HashMap<>();
    private int maxFreq = 0;

    public void push(int val) {
        int f = freq.merge(val, 1, Integer::sum);
        maxFreq = Math.max(maxFreq, f);
        group.computeIfAbsent(f, k -> new ArrayDeque<>()).push(val);
    }

    public int pop() {
        int val = group.get(maxFreq).pop();
        freq.put(val, maxFreq - 1);
        if (group.get(maxFreq).isEmpty()) maxFreq--;
        return val;
    }

    public static void main(String[] args) {
        LC0895_MaximumFrequencyStack fs = new LC0895_MaximumFrequencyStack();
        fs.push(5); fs.push(7); fs.push(5);
        System.out.println(fs.pop()); // 5
    }
}

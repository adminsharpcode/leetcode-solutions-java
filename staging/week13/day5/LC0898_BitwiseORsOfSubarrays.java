import java.util.*;

/**
 * Problem: 898. Bitwise ORs of Subarrays
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Bit Manipulation
 *
 * Algorithm:
 * Maintain frontier set of subarray ORs ending at index i (bounded by <= 32 distinct monotone values).
 *
 * Time Complexity: O(N log W)
 * Space Complexity: O(N log W)
 */
public class LC0898_BitwiseORsOfSubarrays {
    public int subarrayBitwiseORs(int[] arr) {
        Set<Integer> all = new HashSet<>(), cur = new HashSet<>();
        for (int x : arr) {
            Set<Integer> next = new HashSet<>();
            next.add(x);
            for (int v : cur) next.add(v | x);
            all.addAll(next);
            cur = next;
        }
        return all.size();
    }

    public static void main(String[] args) {
        LC0898_BitwiseORsOfSubarrays sol = new LC0898_BitwiseORsOfSubarrays();
        System.out.println(sol.subarrayBitwiseORs(new int[]{1, 1, 2})); // 3
    }
}

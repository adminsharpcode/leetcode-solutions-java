import java.util.*;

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

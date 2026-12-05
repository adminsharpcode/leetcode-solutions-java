import java.util.*;

/**
 * Problem: 679. 24 Game
 * Difficulty: Hard
 * Category: Array, Math, Backtracking
 *
 * Algorithm:
 * Pairwise floating-point backtracking reducing list size from 4 down to 1 checking |x - 24| < 1e-6.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0679_24Game {
    public boolean judgePoint24(int[] cards) {
        List<Double> nums = new ArrayList<>();
        for (int c : cards) nums.add((double) c);
        return solve(nums);
    }

    private boolean solve(List<Double> nums) {
        if (nums.size() == 1) return Math.abs(nums.get(0) - 24.0) < 1e-6;
        for (int i = 0; i < nums.size(); i++) {
            for (int j = i + 1; j < nums.size(); j++) {
                List<Double> next = new ArrayList<>();
                for (int k = 0; k < nums.size(); k++) if (k != i && k != j) next.add(nums.get(k));
                double a = nums.get(i), b = nums.get(j);
                List<Double> cands = new ArrayList<>(Arrays.asList(a + b, a - b, b - a, a * b));
                if (Math.abs(b) > 1e-6) cands.add(a / b);
                if (Math.abs(a) > 1e-6) cands.add(b / a);
                for (double val : cands) {
                    next.add(val);
                    if (solve(next)) return true;
                    next.remove(next.size() - 1);
                }
            }
        }
        return false;
    }

    public static void main(String[] args) {
        LC0679_24Game sol = new LC0679_24Game();
        System.out.println(sol.judgePoint24(new int[]{4, 1, 8, 7})); // true
    }
}

import java.util.*;

/**
 * Problem: 528. Random Pick with Weight
 * Difficulty: Medium
 * Category: Array, Math, Binary Search, Prefix Sum, Randomized
 *
 * Algorithm:
 * Precompute prefix weights and binary search a uniform target in [1, totalWeight].
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(N)
 */
public class LC0528_RandomPickWithWeight {
    private final int[] prefix;
    private final Random rand = new Random();

    public LC0528_RandomPickWithWeight(int[] w) {
        prefix = new int[w.length];
        prefix[0] = w[0];
        for (int i = 1; i < w.length; i++) prefix[i] = prefix[i - 1] + w[i];
    }

    public int pickIndex() {
        int target = rand.nextInt(prefix[prefix.length - 1]) + 1;
        int lo = 0, hi = prefix.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (prefix[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC0528_RandomPickWithWeight picker = new LC0528_RandomPickWithWeight(new int[]{1, 3});
        System.out.println(picker.pickIndex());
    }
}

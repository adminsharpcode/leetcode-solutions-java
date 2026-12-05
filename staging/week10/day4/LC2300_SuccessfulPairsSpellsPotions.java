import java.util.*;

/**
 * Problem: 2300. Successful Pairs of Spells and Potions
 * Difficulty: Medium
 * Category: Array, Two Pointers, Binary Search, Sorting
 *
 * Algorithm:
 * Sort potions ascending; for each spell compute ceil(success / spell) threshold and binary search first valid index.
 *
 * Time Complexity: O(N log M)
 * Space Complexity: O(1)
 */
public class LC2300_SuccessfulPairsSpellsPotions {
    public int[] successfulPairs(int[] spells, int[] potions, long success) {
        Arrays.sort(potions);
        int m = potions.length;
        int[] res = new int[spells.length];
        for (int i = 0; i < spells.length; i++) {
            long minPot = (success + spells[i] - 1) / spells[i];
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = lo + (hi - lo) / 2;
                if (potions[mid] >= minPot) hi = mid;
                else lo = mid + 1;
            }
            res[i] = m - lo;
        }
        return res;
    }

    public static void main(String[] args) {
        LC2300_SuccessfulPairsSpellsPotions sol = new LC2300_SuccessfulPairsSpellsPotions();
        System.out.println(Arrays.toString(sol.successfulPairs(new int[]{5,1,3}, new int[]{1,2,3,4,5}, 7))); // [4,0,3]
    }
}

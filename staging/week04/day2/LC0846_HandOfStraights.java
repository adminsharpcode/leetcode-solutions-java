import java.util.*;

/**
 * Problem: 846. Hand of Straights
 * Difficulty: Medium
 * Category: Array, Hash Table, Greedy, Sorting
 *
 * Algorithm:
 * Count card frequencies in a sorted TreeMap.
 * Repeatedly start a consecutive run of length groupSize from the smallest available card.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0846_HandOfStraights {

    public boolean isNStraightHand(int[] hand, int groupSize) {
        if (hand.length % groupSize != 0) return false;
        TreeMap<Integer, Integer> counts = new TreeMap<>();
        for (int card : hand) counts.merge(card, 1, Integer::sum);

        while (!counts.isEmpty()) {
            int first = counts.firstKey();
            for (int card = first; card < first + groupSize; card++) {
                Integer c = counts.get(card);
                if (c == null) return false;
                if (c == 1) counts.remove(card);
                else counts.put(card, c - 1);
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0846_HandOfStraights sol = new LC0846_HandOfStraights();
        System.out.println(sol.isNStraightHand(new int[]{1,2,3,6,2,3,4,7,8}, 3)); // true
    }
}

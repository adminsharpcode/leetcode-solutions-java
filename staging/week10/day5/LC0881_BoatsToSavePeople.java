import java.util.*;

/**
 * Problem: 881. Boats to Save People
 * Difficulty: Medium
 * Category: Array, Two Pointers, Greedy, Sorting
 *
 * Algorithm:
 * Sort weights ascending and greedily pair heaviest person with lightest person whenever sum <= limit.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0881_BoatsToSavePeople {
    public int numRescueBoats(int[] people, int limit) {
        Arrays.sort(people);
        int l = 0, r = people.length - 1, boats = 0;
        while (l <= r) {
            if (people[l] + people[r] <= limit) l++;
            r--;
            boats++;
        }
        return boats;
    }

    public static void main(String[] args) {
        LC0881_BoatsToSavePeople sol = new LC0881_BoatsToSavePeople();
        System.out.println(sol.numRescueBoats(new int[]{3,2,2,1}, 3)); // 3
    }
}

/**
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

/**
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

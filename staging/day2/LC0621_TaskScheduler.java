/**
 * Problem: 621. Task Scheduler
 * Difficulty: Medium
 * Category: Array, Hash Table, Greedy, Sorting, Heap, Counting
 *
 * Algorithm:
 * Compute max frequency maxF and count of tasks tied at maxF.
 * Minimum slots needed = max(tasks.length, (maxF - 1) * (n + 1) + countMax).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0621_TaskScheduler {

    public int leastInterval(char[] tasks, int n) {
        int[] freq = new int[26];
        int maxFreq = 0;
        for (char t : tasks) {
            maxFreq = Math.max(maxFreq, ++freq[t - 'A']);
        }
        int maxCount = 0;
        for (int f : freq) {
            if (f == maxFreq) maxCount++;
        }
        int frameLen = (maxFreq - 1) * (n + 1) + maxCount;
        return Math.max(tasks.length, frameLen);
    }

    public static void main(String[] args) {
        LC0621_TaskScheduler sol = new LC0621_TaskScheduler();
        System.out.println(sol.leastInterval(new char[]{'A','A','A','B','B','B'}, 2)); // 8
    }
}

/**
 * Problem: 374. Guess Number Higher or Lower
 * Difficulty: Easy
 * Category: Binary Search, Interactive
 *
 * Algorithm:
 * Standard closed-interval binary search narrowing pick range using guess(mid) comparator.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0374_GuessNumberHigherOrLower {
    private int target = 6;
    private int guess(int num) { return Integer.compare(target, num); }

    public int guessNumber(int n) {
        int lo = 1, hi = n;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            int g = guess(mid);
            if (g == 0) return mid;
            if (g < 0) hi = mid - 1;
            else lo = mid + 1;
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0374_GuessNumberHigherOrLower sol = new LC0374_GuessNumberHigherOrLower();
        System.out.println(sol.guessNumber(10)); // 6
    }
}

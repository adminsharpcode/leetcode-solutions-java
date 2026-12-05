/**
 * Problem: 744. Find Smallest Letter Greater Than Target
 * Difficulty: Easy
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Lower-bound binary search wrapping around to index 0 when target >= last letter.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0744_SmallestLetterGreaterThanTarget {
    public char nextGreatestLetter(char[] letters, char target) {
        int lo = 0, hi = letters.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (letters[mid] <= target) lo = mid + 1;
            else hi = mid - 1;
        }
        return letters[lo % letters.length];
    }

    public static void main(String[] args) {
        LC0744_SmallestLetterGreaterThanTarget sol = new LC0744_SmallestLetterGreaterThanTarget();
        System.out.println(sol.nextGreatestLetter(new char[]{'c','f','j'}, 'a')); // c
    }
}

import java.util.*;

/**
 * Problem: 1356. Sort Integers by The Number of 1 Bits
 * Difficulty: Easy
 * Category: Array, Bit Manipulation, Sorting
 *
 * Algorithm:
 * Sort boxed copy by (Integer.bitCount(x), x) ascending and copy back to primitive array.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC1356_SortIntegersByNumberOf1Bits {
    public int[] sortByBits(int[] arr) {
        Integer[] box = new Integer[arr.length];
        for (int i = 0; i < arr.length; i++) box[i] = arr[i];
        Arrays.sort(box, (a, b) -> {
            int ca = Integer.bitCount(a), cb = Integer.bitCount(b);
            return ca != cb ? ca - cb : a - b;
        });
        for (int i = 0; i < arr.length; i++) arr[i] = box[i];
        return arr;
    }

    public static void main(String[] args) {
        LC1356_SortIntegersByNumberOf1Bits sol = new LC1356_SortIntegersByNumberOf1Bits();
        System.out.println(Arrays.toString(sol.sortByBits(new int[]{0,1,2,3,4,5,6,7,8})));
    }
}

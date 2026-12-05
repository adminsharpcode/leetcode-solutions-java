import java.util.*;

/**
 * Problem: 384. Shuffle an Array
 * Difficulty: Medium
 * Category: Array, Math, Randomized
 *
 * Algorithm:
 * Fisher-Yates uniform in-place shuffle swapping each index i with random index j in [i, n-1].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0384_ShuffleAnArray {
    private final int[] original;
    private final int[] cur;
    private final Random rand = new Random();

    public LC0384_ShuffleAnArray(int[] nums) {
        original = nums.clone();
        cur = nums.clone();
    }

    public int[] reset() {
        System.arraycopy(original, 0, cur, 0, original.length);
        return cur;
    }

    public int[] shuffle() {
        for (int i = 0; i < cur.length; i++) {
            int j = i + rand.nextInt(cur.length - i);
            int tmp = cur[i]; cur[i] = cur[j]; cur[j] = tmp;
        }
        return cur;
    }

    public static void main(String[] args) {
        LC0384_ShuffleAnArray s = new LC0384_ShuffleAnArray(new int[]{1, 2, 3});
        System.out.println(Arrays.toString(s.shuffle()));
        System.out.println(Arrays.toString(s.reset()));
    }
}

import java.util.*;

/**
 * Problem: 1720. Decode XORed Array
 * Difficulty: Easy
 * Category: Array, Bit Manipulation
 *
 * Algorithm:
 * Invert XOR encoding sequentially using arr[i + 1] = arr[i] ^ encoded[i].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1720_DecodeXORedArray {
    public int[] decode(int[] encoded, int first) {
        int[] res = new int[encoded.length + 1];
        res[0] = first;
        for (int i = 0; i < encoded.length; i++) res[i + 1] = res[i] ^ encoded[i];
        return res;
    }

    public static void main(String[] args) {
        LC1720_DecodeXORedArray sol = new LC1720_DecodeXORedArray();
        System.out.println(Arrays.toString(sol.decode(new int[]{1, 2, 3}, 1))); // [1,0,2,1]
    }
}

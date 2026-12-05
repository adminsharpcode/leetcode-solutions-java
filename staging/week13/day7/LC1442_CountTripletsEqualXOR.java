/**
 * Problem: 1442. Count Triplets That Can Form Two Arrays of Equal XOR
 * Difficulty: Medium
 * Category: Array, Hash Table, Math, Bit Manipulation, Prefix Sum
 *
 * Algorithm:
 * Two subarrays [i..j-1] and [j..k] share equal XOR iff XOR(i..k) == 0, contributing (k - i) valid splits per pair.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1442_CountTripletsEqualXOR {
    public int countTriplets(int[] arr) {
        int n = arr.length, count = 0;
        int[] pref = new int[n + 1];
        for (int i = 0; i < n; i++) pref[i + 1] = pref[i] ^ arr[i];
        for (int i = 0; i < n; i++) {
            for (int k = i + 1; k < n; k++) {
                if (pref[i] == pref[k + 1]) count += k - i;
            }
        }
        return count;
    }

    public static void main(String[] args) {
        LC1442_CountTripletsEqualXOR sol = new LC1442_CountTripletsEqualXOR();
        System.out.println(sol.countTriplets(new int[]{2, 3, 1, 6, 7})); // 4
    }
}

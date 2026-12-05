/**
 * Problem: 902. Numbers At Most N Given Digit Set
 * Difficulty: Hard
 * Category: Array, Math, String, Binary Search, Dynamic Programming
 *
 * Algorithm:
 * Digit DP summing strictly shorter-length combinations plus tight prefix-matched digit counts.
 *
 * Time Complexity: O(K * D)
 * Space Complexity: O(K)
 */
public class LC0902_NumbersAtMostNGivenDigitSet {
    public int atMostNGivenDigitSet(String[] digits, int n) {
        String s = String.valueOf(n);
        int k = s.length(), d = digits.length, total = 0;
        for (int len = 1; len < k; len++) total += (int) Math.pow(d, len);
        for (int i = 0; i < k; i++) {
            boolean hasSame = false;
            for (String dig : digits) {
                if (dig.charAt(0) < s.charAt(i)) total += (int) Math.pow(d, k - 1 - i);
                else if (dig.charAt(0) == s.charAt(i)) hasSame = true;
            }
            if (!hasSame) return total;
        }
        return total + 1;
    }

    public static void main(String[] args) {
        LC0902_NumbersAtMostNGivenDigitSet sol = new LC0902_NumbersAtMostNGivenDigitSet();
        System.out.println(sol.atMostNGivenDigitSet(new String[]{"1","3","5","7"}, 100)); // 20
    }
}

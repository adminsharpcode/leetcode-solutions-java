import java.util.*;

/**
 * Problem: 166. Fraction to Recurring Decimal
 * Difficulty: Medium
 * Category: Hash Table, Math, String
 *
 * Algorithm:
 * Long division recording remainder -> string position in HashMap to detect and parenthesize repeating cycle.
 *
 * Time Complexity: O(D)
 * Space Complexity: O(D)
 */
public class LC0166_FractionRecurringDecimal {
    public String fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        StringBuilder sb = new StringBuilder();
        if ((numerator < 0) ^ (denominator < 0)) sb.append('-');
        long num = Math.abs((long) numerator), den = Math.abs((long) denominator);
        sb.append(num / den);
        long rem = num % den;
        if (rem == 0) return sb.toString();
        sb.append('.');
        Map<Long, Integer> seen = new HashMap<>();
        while (rem != 0) {
            if (seen.containsKey(rem)) {
                sb.insert((int) seen.get(rem), "(").append(')');
                break;
            }
            seen.put(rem, sb.length());
            rem *= 10;
            sb.append(rem / den);
            rem %= den;
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0166_FractionRecurringDecimal sol = new LC0166_FractionRecurringDecimal();
        System.out.println(sol.fractionToDecimal(4, 333)); // 0.(012)
    }
}

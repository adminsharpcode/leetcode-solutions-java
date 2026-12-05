/**
 * Problem: 476. Number Complement
 * Difficulty: Easy
 * Category: Bit Manipulation
 *
 * Algorithm:
 * Construct all-ones mask spanning highest set bit via Integer.highestOneBit(num) and XOR with num.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0476_NumberComplement {
    public int findComplement(int num) {
        int mask = (Integer.highestOneBit(num) << 1) - 1;
        return num ^ mask;
    }

    public static void main(String[] args) {
        LC0476_NumberComplement sol = new LC0476_NumberComplement();
        System.out.println(sol.findComplement(5)); // 2
    }
}

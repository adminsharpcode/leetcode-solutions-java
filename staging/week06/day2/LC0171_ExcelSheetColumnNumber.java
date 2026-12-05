/**
 * Problem: 171. Excel Sheet Column Number
 * Difficulty: Easy
 * Category: Math, String
 *
 * Algorithm:
 * Base-26 positional accumulation shifting left by 26 per character.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0171_ExcelSheetColumnNumber {
    public int titleToNumber(String columnTitle) {
        int res = 0;
        for (char c : columnTitle.toCharArray()) {
            res = res * 26 + (c - 'A' + 1);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0171_ExcelSheetColumnNumber sol = new LC0171_ExcelSheetColumnNumber();
        System.out.println(sol.titleToNumber("AB")); // 28
    }
}

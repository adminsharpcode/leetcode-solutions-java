/**
 * Problem: 168. Excel Sheet Column Title
 * Difficulty: Easy
 * Category: Math, String
 *
 * Algorithm:
 * 1-based bijective base-26 conversion: decrement n before taking modulo 26 each step.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0168_ExcelSheetColumnTitle {
    public String convertToTitle(int columnNumber) {
        StringBuilder sb = new StringBuilder();
        while (columnNumber > 0) {
            columnNumber--;
            sb.append((char) ('A' + columnNumber % 26));
            columnNumber /= 26;
        }
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC0168_ExcelSheetColumnTitle sol = new LC0168_ExcelSheetColumnTitle();
        System.out.println(sol.convertToTitle(28)); // AB
    }
}

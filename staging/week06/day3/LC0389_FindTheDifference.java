/**
 * Problem: 389. Find the Difference
 * Difficulty: Easy
 * Category: Hash Table, String, Bit Manipulation, Sorting
 *
 * Algorithm:
 * XOR every character across both strings; paired characters cancel leaving the extra letter.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0389_FindTheDifference {
    public char findTheDifference(String s, String t) {
        char res = 0;
        for (char c : s.toCharArray()) res ^= c;
        for (char c : t.toCharArray()) res ^= c;
        return res;
    }

    public static void main(String[] args) {
        LC0389_FindTheDifference sol = new LC0389_FindTheDifference();
        System.out.println(sol.findTheDifference("abcd", "abcde")); // e
    }
}

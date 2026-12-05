/**
 * Problem: 917. Reverse Only Letters
 * Difficulty: Easy
 * Category: Two Pointers, String
 *
 * Algorithm:
 * Two pointers skip non-alphabetic symbols and swap alphabetic characters inward.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0917_ReverseOnlyLetters {
    public String reverseOnlyLetters(String s) {
        char[] arr = s.toCharArray();
        int l = 0, r = arr.length - 1;
        while (l < r) {
            while (l < r && !Character.isLetter(arr[l])) l++;
            while (l < r && !Character.isLetter(arr[r])) r--;
            char tmp = arr[l]; arr[l++] = arr[r]; arr[r--] = tmp;
        }
        return new String(arr);
    }

    public static void main(String[] args) {
        LC0917_ReverseOnlyLetters sol = new LC0917_ReverseOnlyLetters();
        System.out.println(sol.reverseOnlyLetters("a-bC-dEf-ghIj")); // j-Ih-gfE-dCba
    }
}

/**
 * Problem: 345. Reverse Vowels of a String
 * Difficulty: Easy
 * Category: Two Pointers, String
 *
 * Algorithm:
 * Two pointers skip non-vowel indices and swap matching vowel pairs inward.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0345_ReverseVowelsOfAString {
    public String reverseVowels(String s) {
        String vowels = "aeiouAEIOU";
        char[] arr = s.toCharArray();
        int l = 0, r = arr.length - 1;
        while (l < r) {
            while (l < r && vowels.indexOf(arr[l]) == -1) l++;
            while (l < r && vowels.indexOf(arr[r]) == -1) r--;
            char tmp = arr[l]; arr[l++] = arr[r]; arr[r--] = tmp;
        }
        return new String(arr);
    }

    public static void main(String[] args) {
        LC0345_ReverseVowelsOfAString sol = new LC0345_ReverseVowelsOfAString();
        System.out.println(sol.reverseVowels("IceCreAm")); // AceCreIm
    }
}

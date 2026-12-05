/**
 * Problem: 557. Reverse Words in a String III
 * Difficulty: Easy
 * Category: Two Pointers, String
 *
 * Algorithm:
 * Scan space-delimited word spans and reverse each word span in-place inside a char array.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0557_ReverseWordsInAStringIII {
    public String reverseWords(String s) {
        char[] arr = s.toCharArray();
        int start = 0;
        for (int end = 0; end <= arr.length; end++) {
            if (end == arr.length || arr[end] == ' ') {
                int l = start, r = end - 1;
                while (l < r) { char tmp = arr[l]; arr[l++] = arr[r]; arr[r--] = tmp; }
                start = end + 1;
            }
        }
        return new String(arr);
    }

    public static void main(String[] args) {
        LC0557_ReverseWordsInAStringIII sol = new LC0557_ReverseWordsInAStringIII();
        System.out.println(sol.reverseWords("Let's take LeetCode contest"));
    }
}

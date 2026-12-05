/**
 * Problem: 1456. Maximum Number of Vowels in a Substring of Given Length
 * Difficulty: Medium
 * Category: String, Sliding Window
 *
 * Algorithm:
 * Fixed-width sliding window of size k adding incoming vowel and subtracting outgoing vowel.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1456_MaxVowelsInSubstring {
    public int maxVowels(String s, int k) {
        int cnt = 0, best = 0;
        for (int i = 0; i < s.length(); i++) {
            if (isVowel(s.charAt(i))) cnt++;
            if (i >= k && isVowel(s.charAt(i - k))) cnt--;
            best = Math.max(best, cnt);
        }
        return best;
    }

    private boolean isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u';
    }

    public static void main(String[] args) {
        LC1456_MaxVowelsInSubstring sol = new LC1456_MaxVowelsInSubstring();
        System.out.println(sol.maxVowels("abciiidef", 3)); // 3
    }
}

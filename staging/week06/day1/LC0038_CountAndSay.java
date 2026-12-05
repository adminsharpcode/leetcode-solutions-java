/**
 * Problem: 38. Count and Say
 * Difficulty: Medium
 * Category: String
 *
 * Algorithm:
 * Iteratively apply run-length encoding n - 1 times using StringBuilder.
 *
 * Time Complexity: O(N * L)
 * Space Complexity: O(L)
 */
public class LC0038_CountAndSay {
    public String countAndSay(int n) {
        String s = "1";
        for (int step = 1; step < n; step++) {
            StringBuilder sb = new StringBuilder();
            int i = 0;
            while (i < s.length()) {
                char ch = s.charAt(i);
                int cnt = 0;
                while (i < s.length() && s.charAt(i) == ch) { i++; cnt++; }
                sb.append(cnt).append(ch);
            }
            s = sb.toString();
        }
        return s;
    }

    public static void main(String[] args) {
        LC0038_CountAndSay sol = new LC0038_CountAndSay();
        System.out.println(sol.countAndSay(4)); // 1211
    }
}

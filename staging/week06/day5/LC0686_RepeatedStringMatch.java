/**
 * Problem: 686. Repeated String Match
 * Difficulty: Medium
 * Category: String, String Matching
 *
 * Algorithm:
 * Repeat a until length >= b.length(), check containment, and try one additional repetition for boundary overlap.
 *
 * Time Complexity: O(N * M)
 * Space Complexity: O(N + M)
 */
public class LC0686_RepeatedStringMatch {
    public int repeatedStringMatch(String a, String b) {
        StringBuilder sb = new StringBuilder();
        int count = 0;
        while (sb.length() < b.length()) {
            sb.append(a);
            count++;
        }
        if (sb.indexOf(b) != -1) return count;
        sb.append(a);
        return sb.indexOf(b) != -1 ? count + 1 : -1;
    }

    public static void main(String[] args) {
        LC0686_RepeatedStringMatch sol = new LC0686_RepeatedStringMatch();
        System.out.println(sol.repeatedStringMatch("abcd", "cdabcdab")); // 3
    }
}

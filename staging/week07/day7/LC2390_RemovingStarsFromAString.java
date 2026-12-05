/**
 * Problem: 2390. Removing Stars From a String
 * Difficulty: Medium
 * Category: String, Stack, Simulation
 *
 * Algorithm:
 * StringBuilder stack pushing non-star characters and deleting trailing character on '*'.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC2390_RemovingStarsFromAString {
    public String removeStars(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (c == '*') sb.deleteCharAt(sb.length() - 1);
            else sb.append(c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC2390_RemovingStarsFromAString sol = new LC2390_RemovingStarsFromAString();
        System.out.println(sol.removeStars("leet**cod*e")); // lecoe
    }
}

/**
 * Problem: 844. Backspace String Compare
 * Difficulty: Easy
 * Category: Two Pointers, String, Stack, Simulation
 *
 * Algorithm:
 * Traverse both strings right-to-left skipping characters cancelled by '#' counts in O(1) space.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(1)
 */
public class LC0844_BackspaceStringCompare {
    public boolean backspaceCompare(String s, String t) {
        int i = s.length() - 1, j = t.length() - 1, skipS = 0, skipT = 0;
        while (i >= 0 || j >= 0) {
            while (i >= 0) {
                if (s.charAt(i) == '#') { skipS++; i--; }
                else if (skipS > 0) { skipS--; i--; }
                else break;
            }
            while (j >= 0) {
                if (t.charAt(j) == '#') { skipT++; j--; }
                else if (skipT > 0) { skipT--; j--; }
                else break;
            }
            if (i >= 0 && j >= 0 && s.charAt(i) != t.charAt(j)) return false;
            if ((i >= 0) != (j >= 0)) return false;
            i--; j--;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0844_BackspaceStringCompare sol = new LC0844_BackspaceStringCompare();
        System.out.println(sol.backspaceCompare("ab#c", "ad#c")); // true
    }
}

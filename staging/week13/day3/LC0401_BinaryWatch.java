import java.util.*;

/**
 * Problem: 401. Binary Watch
 * Difficulty: Easy
 * Category: Backtracking, Bit Manipulation
 *
 * Algorithm:
 * Enumerate all (h, m) pairs in [0..11] x [0..59] matching Integer.bitCount(h) + Integer.bitCount(m) == turnedOn.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0401_BinaryWatch {
    public List<String> readBinaryWatch(int turnedOn) {
        List<String> res = new ArrayList<>();
        for (int h = 0; h < 12; h++) {
            for (int m = 0; m < 60; m++) {
                if (Integer.bitCount(h) + Integer.bitCount(m) == turnedOn) {
                    res.add(h + (m < 10 ? ":0" : ":") + m);
                }
            }
        }
        return res;
    }

    public static void main(String[] args) {
        LC0401_BinaryWatch sol = new LC0401_BinaryWatch();
        System.out.println(sol.readBinaryWatch(1));
    }
}

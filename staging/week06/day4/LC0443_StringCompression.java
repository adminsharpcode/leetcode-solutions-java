/**
 * Problem: 443. String Compression
 * Difficulty: Medium
 * Category: Two Pointers, String
 *
 * Algorithm:
 * Two-pointer in-place run-length writer compressing repeated blocks directly into chars.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0443_StringCompression {
    public int compress(char[] chars) {
        int write = 0, read = 0;
        while (read < chars.length) {
            char cur = chars[read];
            int count = 0;
            while (read < chars.length && chars[read] == cur) { read++; count++; }
            chars[write++] = cur;
            if (count > 1) {
                for (char d : String.valueOf(count).toCharArray()) chars[write++] = d;
            }
        }
        return write;
    }

    public static void main(String[] args) {
        LC0443_StringCompression sol = new LC0443_StringCompression();
        char[] c = {'a','a','b','b','c','c','c'};
        System.out.println(sol.compress(c)); // 6
    }
}

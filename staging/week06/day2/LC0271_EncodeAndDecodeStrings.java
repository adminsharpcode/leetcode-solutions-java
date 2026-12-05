import java.util.*;

/**
 * Problem: 271. Encode and Decode Strings
 * Difficulty: Medium
 * Category: Array, String, Design
 *
 * Algorithm:
 * Length-prefixed framing "len#payload" avoids delimiter collision across arbitrary ASCII/Unicode text.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0271_EncodeAndDecodeStrings {
    public String encode(List<String> strs) {
        StringBuilder sb = new StringBuilder();
        for (String s : strs) sb.append(s.length()).append('#').append(s);
        return sb.toString();
    }

    public List<String> decode(String s) {
        List<String> res = new ArrayList<>();
        int i = 0;
        while (i < s.length()) {
            int slash = s.indexOf('#', i);
            int len = Integer.parseInt(s.substring(i, slash));
            res.add(s.substring(slash + 1, slash + 1 + len));
            i = slash + 1 + len;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0271_EncodeAndDecodeStrings codec = new LC0271_EncodeAndDecodeStrings();
        String enc = codec.encode(Arrays.asList("Hello", "World#42"));
        System.out.println(codec.decode(enc));
    }
}

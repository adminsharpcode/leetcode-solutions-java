WEEK_NUM = 6
WEEK_THEME = "Strings, Parsing & Sliding Window"

DAYS = {
    1: [
        ("LC0038_CountAndSay.java", "LC0038 Count and Say", """/**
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
"""),
        ("LC0067_AddBinary.java", "LC0067 Add Binary", """/**
 * Problem: 67. Add Binary
 * Difficulty: Easy
 * Category: Math, String, Bit Manipulation, Simulation
 *
 * Algorithm:
 * Add bits backward from LSB to MSB tracking carry, then reverse StringBuilder.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0067_AddBinary {
    public String addBinary(String a, String b) {
        StringBuilder sb = new StringBuilder();
        int i = a.length() - 1, j = b.length() - 1, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int sum = carry;
            if (i >= 0) sum += a.charAt(i--) - '0';
            if (j >= 0) sum += b.charAt(j--) - '0';
            sb.append(sum % 2);
            carry = sum / 2;
        }
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC0067_AddBinary sol = new LC0067_AddBinary();
        System.out.println(sol.addBinary("1010", "1011")); // 10101
    }
}
"""),
        ("LC0068_TextJustification.java", "LC0068 Text Justification", """import java.util.*;

/**
 * Problem: 68. Text Justification
 * Difficulty: Hard
 * Category: Array, String, Simulation
 *
 * Algorithm:
 * Greedily pack words per line up to maxWidth; distribute spaces evenly with remainder left-biased except on last line.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0068_TextJustification {
    public List<String> fullJustify(String[] words, int maxWidth) {
        List<String> res = new ArrayList<>();
        int i = 0;
        while (i < words.length) {
            int j = i + 1, lineLen = words[i].length();
            while (j < words.length && lineLen + 1 + words[j].length() <= maxWidth) {
                lineLen += 1 + words[j++].length();
            }
            int gaps = j - i - 1;
            StringBuilder sb = new StringBuilder();
            if (j == words.length || gaps == 0) {
                for (int k = i; k < j; k++) {
                    if (k > i) sb.append(' ');
                    sb.append(words[k]);
                }
                while (sb.length() < maxWidth) sb.append(' ');
            } else {
                int totalChars = 0;
                for (int k = i; k < j; k++) totalChars += words[k].length();
                int spaces = maxWidth - totalChars;
                int base = spaces / gaps, extra = spaces % gaps;
                for (int k = i; k < j; k++) {
                    sb.append(words[k]);
                    if (k < j - 1) {
                        int sp = base + (k - i < extra ? 1 : 0);
                        for (int s = 0; s < sp; s++) sb.append(' ');
                    }
                }
            }
            res.add(sb.toString());
            i = j;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0068_TextJustification sol = new LC0068_TextJustification();
        System.out.println(sol.fullJustify(new String[]{"This","is","an","example","of","text"}, 16));
    }
}
"""),
        ("LC0151_ReverseWordsInAString.java", "LC0151 Reverse Words in a String", """/**
 * Problem: 151. Reverse Words in a String
 * Difficulty: Medium
 * Category: Two Pointers, String
 *
 * Algorithm:
 * Scan tokens backward from end of string skipping whitespace and appending space-delimited words.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0151_ReverseWordsInAString {
    public String reverseWords(String s) {
        StringBuilder sb = new StringBuilder();
        int i = s.length() - 1;
        while (i >= 0) {
            while (i >= 0 && s.charAt(i) == ' ') i--;
            if (i < 0) break;
            int end = i;
            while (i >= 0 && s.charAt(i) != ' ') i--;
            if (sb.length() > 0) sb.append(' ');
            sb.append(s, i + 1, end + 1);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0151_ReverseWordsInAString sol = new LC0151_ReverseWordsInAString();
        System.out.println(sol.reverseWords("  the sky is blue  "));
    }
}
"""),
        ("LC0165_CompareVersionNumbers.java", "LC0165 Compare Version Numbers", """/**
 * Problem: 165. Compare Version Numbers
 * Difficulty: Medium
 * Category: Two Pointers, String
 *
 * Algorithm:
 * Parse dot-separated revision integers simultaneously using two pointers, treating missing trailing segments as zero.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(1)
 */
public class LC0165_CompareVersionNumbers {
    public int compareVersion(String version1, String version2) {
        int i = 0, j = 0, n1 = version1.length(), n2 = version2.length();
        while (i < n1 || j < n2) {
            int v1 = 0, v2 = 0;
            while (i < n1 && version1.charAt(i) != '.') v1 = v1 * 10 + (version1.charAt(i++) - '0');
            while (j < n2 && version2.charAt(j) != '.') v2 = v2 * 10 + (version2.charAt(j++) - '0');
            if (v1 != v2) return v1 < v2 ? -1 : 1;
            i++; j++;
        }
        return 0;
    }

    public static void main(String[] args) {
        LC0165_CompareVersionNumbers sol = new LC0165_CompareVersionNumbers();
        System.out.println(sol.compareVersion("1.01", "1.001")); // 0
    }
}
"""),
        ("LC0168_ExcelSheetColumnTitle.java", "LC0168 Excel Sheet Column Title", """/**
 * Problem: 168. Excel Sheet Column Title
 * Difficulty: Easy
 * Category: Math, String
 *
 * Algorithm:
 * 1-based bijective base-26 conversion: decrement n before taking modulo 26 each step.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0168_ExcelSheetColumnTitle {
    public String convertToTitle(int columnNumber) {
        StringBuilder sb = new StringBuilder();
        while (columnNumber > 0) {
            columnNumber--;
            sb.append((char) ('A' + columnNumber % 26));
            columnNumber /= 26;
        }
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC0168_ExcelSheetColumnTitle sol = new LC0168_ExcelSheetColumnTitle();
        System.out.println(sol.convertToTitle(28)); // AB
    }
}
""")
    ],
    2: [
        ("LC0171_ExcelSheetColumnNumber.java", "LC0171 Excel Sheet Column Number", """/**
 * Problem: 171. Excel Sheet Column Number
 * Difficulty: Easy
 * Category: Math, String
 *
 * Algorithm:
 * Base-26 positional accumulation shifting left by 26 per character.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0171_ExcelSheetColumnNumber {
    public int titleToNumber(String columnTitle) {
        int res = 0;
        for (char c : columnTitle.toCharArray()) {
            res = res * 26 + (c - 'A' + 1);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0171_ExcelSheetColumnNumber sol = new LC0171_ExcelSheetColumnNumber();
        System.out.println(sol.titleToNumber("AB")); // 28
    }
}
"""),
        ("LC0187_RepeatedDNASequences.java", "LC0187 Repeated DNA Sequences", """import java.util.*;

/**
 * Problem: 187. Repeated DNA Sequences
 * Difficulty: Medium
 * Category: Hash Table, String, Bit Manipulation, Sliding Window
 *
 * Algorithm:
 * Track 10-letter substrings across seen and repeated HashSets in one linear sweep.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0187_RepeatedDNASequences {
    public List<String> findRepeatedDnaSequences(String s) {
        Set<String> seen = new HashSet<>(), dup = new HashSet<>();
        for (int i = 0; i <= s.length() - 10; i++) {
            String sub = s.substring(i, i + 10);
            if (!seen.add(sub)) dup.add(sub);
        }
        return new ArrayList<>(dup);
    }

    public static void main(String[] args) {
        LC0187_RepeatedDNASequences sol = new LC0187_RepeatedDNASequences();
        System.out.println(sol.findRepeatedDnaSequences("AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"));
    }
}
"""),
        ("LC0205_IsomorphicStrings.java", "LC0205 Isomorphic Strings", """/**
 * Problem: 205. Isomorphic Strings
 * Difficulty: Easy
 * Category: Hash Table, String
 *
 * Algorithm:
 * Maintain parallel arrays recording last seen 1-based position of each ASCII character in s and t.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0205_IsomorphicStrings {
    public boolean isIsomorphic(String s, String t) {
        int[] m1 = new int[256], m2 = new int[256];
        for (int i = 0; i < s.length(); i++) {
            if (m1[s.charAt(i)] != m2[t.charAt(i)]) return false;
            m1[s.charAt(i)] = i + 1;
            m2[t.charAt(i)] = i + 1;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0205_IsomorphicStrings sol = new LC0205_IsomorphicStrings();
        System.out.println(sol.isIsomorphic("egg", "add")); // true
    }
}
"""),
        ("LC0214_ShortestPalindrome.java", "LC0214 Shortest Palindrome", """/**
 * Problem: 214. Shortest Palindrome
 * Difficulty: Hard
 * Category: String, Rolling Hash, KMP
 *
 * Algorithm:
 * KMP failure table on s + "#" + reverse(s) yields the longest palindromic prefix length directly.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0214_ShortestPalindrome {
    public String shortestPalindrome(String s) {
        String rev = new StringBuilder(s).reverse().toString();
        String combined = s + "#" + rev;
        int[] lps = new int[combined.length()];
        for (int i = 1; i < combined.length(); i++) {
            int j = lps[i - 1];
            while (j > 0 && combined.charAt(i) != combined.charAt(j)) j = lps[j - 1];
            if (combined.charAt(i) == combined.charAt(j)) j++;
            lps[i] = j;
        }
        return rev.substring(0, s.length() - lps[combined.length() - 1]) + s;
    }

    public static void main(String[] args) {
        LC0214_ShortestPalindrome sol = new LC0214_ShortestPalindrome();
        System.out.println(sol.shortestPalindrome("aacecaaa")); // aaacecaaa
    }
}
"""),
        ("LC0249_GroupShiftedStrings.java", "LC0249 Group Shifted Strings", """import java.util.*;

/**
 * Problem: 249. Group Shifted Strings
 * Difficulty: Medium
 * Category: Array, Hash Table, String
 *
 * Algorithm:
 * Normalize each string by shifting every character relative to its first character modulo 26.
 *
 * Time Complexity: O(N * L)
 * Space Complexity: O(N * L)
 */
public class LC0249_GroupShiftedStrings {
    public List<List<String>> groupStrings(String[] strings) {
        Map<String, List<String>> map = new HashMap<>();
        for (String s : strings) {
            StringBuilder key = new StringBuilder();
            int base = s.charAt(0);
            for (int i = 0; i < s.length(); i++) {
                key.append((s.charAt(i) - base + 26) % 26).append(',');
            }
            map.computeIfAbsent(key.toString(), k -> new ArrayList<>()).add(s);
        }
        return new ArrayList<>(map.values());
    }

    public static void main(String[] args) {
        LC0249_GroupShiftedStrings sol = new LC0249_GroupShiftedStrings();
        System.out.println(sol.groupStrings(new String[]{"abc","bcd","acef","xyz","az","ba","a","z"}));
    }
}
"""),
        ("LC0271_EncodeAndDecodeStrings.java", "LC0271 Encode and Decode Strings", """import java.util.*;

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
""")
    ],
    3: [
        ("LC0290_WordPattern.java", "LC0290 Word Pattern", """import java.util.*;

/**
 * Problem: 290. Word Pattern
 * Difficulty: Easy
 * Category: Hash Table, String
 *
 * Algorithm:
 * Maintain bidirectional bijection between pattern characters and whitespace-split words.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0290_WordPattern {
    public boolean wordPattern(String pattern, String s) {
        String[] words = s.split(" ");
        if (words.length != pattern.length()) return false;
        Map<Object, Integer> idxMap = new HashMap<>();
        for (int i = 0; i < words.length; i++) {
            Integer a = idxMap.put(pattern.charAt(i), i);
            Integer b = idxMap.put(words[i], i);
            if (!Objects.equals(a, b)) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0290_WordPattern sol = new LC0290_WordPattern();
        System.out.println(sol.wordPattern("abba", "dog cat cat dog")); // true
    }
}
"""),
        ("LC0344_ReverseString.java", "LC0344 Reverse String", """/**
 * Problem: 344. Reverse String
 * Difficulty: Easy
 * Category: Two Pointers, String
 *
 * Algorithm:
 * In-place inward two-pointer character swap.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0344_ReverseString {
    public void reverseString(char[] s) {
        int l = 0, r = s.length - 1;
        while (l < r) {
            char tmp = s[l]; s[l++] = s[r]; s[r--] = tmp;
        }
    }

    public static void main(String[] args) {
        LC0344_ReverseString sol = new LC0344_ReverseString();
        char[] c = "hello".toCharArray();
        sol.reverseString(c);
        System.out.println(new String(c)); // olleh
    }
}
"""),
        ("LC0345_ReverseVowelsOfAString.java", "LC0345 Reverse Vowels of a String", """/**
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
"""),
        ("LC0383_RansomNote.java", "LC0383 Ransom Note", """/**
 * Problem: 383. Ransom Note
 * Difficulty: Easy
 * Category: Hash Table, String, Counting
 *
 * Algorithm:
 * Count 26 lowercase frequencies in magazine and decrement per letter in ransomNote.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(1)
 */
public class LC0383_RansomNote {
    public boolean canConstruct(String ransomNote, String magazine) {
        int[] freq = new int[26];
        for (char c : magazine.toCharArray()) freq[c - 'a']++;
        for (char c : ransomNote.toCharArray()) {
            if (--freq[c - 'a'] < 0) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0383_RansomNote sol = new LC0383_RansomNote();
        System.out.println(sol.canConstruct("aa", "aab")); // true
    }
}
"""),
        ("LC0387_FirstUniqueCharacter.java", "LC0387 First Unique Character in a String", """/**
 * Problem: 387. First Unique Character in a String
 * Difficulty: Easy
 * Category: Hash Table, String, Counting
 *
 * Algorithm:
 * Count occurrences in a 26-slot array, then return earliest index with count 1.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0387_FirstUniqueCharacter {
    public int firstUniqChar(String s) {
        int[] freq = new int[26];
        for (int i = 0; i < s.length(); i++) freq[s.charAt(i) - 'a']++;
        for (int i = 0; i < s.length(); i++) if (freq[s.charAt(i) - 'a'] == 1) return i;
        return -1;
    }

    public static void main(String[] args) {
        LC0387_FirstUniqueCharacter sol = new LC0387_FirstUniqueCharacter();
        System.out.println(sol.firstUniqChar("loveleetcode")); // 2
    }
}
"""),
        ("LC0389_FindTheDifference.java", "LC0389 Find the Difference", """/**
 * Problem: 389. Find the Difference
 * Difficulty: Easy
 * Category: Hash Table, String, Bit Manipulation, Sorting
 *
 * Algorithm:
 * XOR every character across both strings; paired characters cancel leaving the extra letter.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0389_FindTheDifference {
    public char findTheDifference(String s, String t) {
        char res = 0;
        for (char c : s.toCharArray()) res ^= c;
        for (char c : t.toCharArray()) res ^= c;
        return res;
    }

    public static void main(String[] args) {
        LC0389_FindTheDifference sol = new LC0389_FindTheDifference();
        System.out.println(sol.findTheDifference("abcd", "abcde")); // e
    }
}
""")
    ],
    4: [
        ("LC0392_IsSubsequence.java", "LC0392 Is Subsequence", """/**
 * Problem: 392. Is Subsequence
 * Difficulty: Easy
 * Category: Two Pointers, String, Dynamic Programming
 *
 * Algorithm:
 * Two pointers advancing through s whenever characters match across t.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0392_IsSubsequence {
    public boolean isSubsequence(String s, String t) {
        int i = 0;
        for (int j = 0; j < t.length() && i < s.length(); j++) {
            if (s.charAt(i) == t.charAt(j)) i++;
        }
        return i == s.length();
    }

    public static void main(String[] args) {
        LC0392_IsSubsequence sol = new LC0392_IsSubsequence();
        System.out.println(sol.isSubsequence("abc", "ahbgdc")); // true
    }
}
"""),
        ("LC0409_LongestPalindrome.java", "LC0409 Longest Palindrome", """/**
 * Problem: 409. Longest Palindrome
 * Difficulty: Easy
 * Category: Hash Table, String, Greedy
 *
 * Algorithm:
 * Count ASCII frequencies; pair every even part and include at most one odd center character.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0409_LongestPalindrome {
    public int longestPalindrome(String s) {
        int[] freq = new int[128];
        for (char c : s.toCharArray()) freq[c]++;
        int len = 0;
        for (int f : freq) {
            len += (f / 2) * 2;
            if (len % 2 == 0 && f % 2 == 1) len++;
        }
        return len;
    }

    public static void main(String[] args) {
        LC0409_LongestPalindrome sol = new LC0409_LongestPalindrome();
        System.out.println(sol.longestPalindrome("abccccdd")); // 7
    }
}
"""),
        ("LC0415_AddStrings.java", "LC0415 Add Strings", """/**
 * Problem: 415. Add Strings
 * Difficulty: Easy
 * Category: Math, String, Simulation
 *
 * Algorithm:
 * Schoolbook digit-by-digit addition backward tracking carry without integer parsing.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC0415_AddStrings {
    public String addStrings(String num1, String num2) {
        StringBuilder sb = new StringBuilder();
        int i = num1.length() - 1, j = num2.length() - 1, carry = 0;
        while (i >= 0 || j >= 0 || carry > 0) {
            int sum = carry;
            if (i >= 0) sum += num1.charAt(i--) - '0';
            if (j >= 0) sum += num2.charAt(j--) - '0';
            sb.append(sum % 10);
            carry = sum / 10;
        }
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC0415_AddStrings sol = new LC0415_AddStrings();
        System.out.println(sol.addStrings("456", "77")); // 533
    }
}
"""),
        ("LC0438_FindAllAnagramsInAString.java", "LC0438 Find All Anagrams in a String", """import java.util.*;

/**
 * Problem: 438. Find All Anagrams in a String
 * Difficulty: Medium
 * Category: Hash Table, String, Sliding Window
 *
 * Algorithm:
 * Fixed-size frequency window comparing 26-bucket character counts across s and p.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0438_FindAllAnagramsInAString {
    public List<Integer> findAnagrams(String s, String p) {
        List<Integer> res = new ArrayList<>();
        if (s.length() < p.length()) return res;
        int[] pCnt = new int[26], wCnt = new int[26];
        for (int i = 0; i < p.length(); i++) {
            pCnt[p.charAt(i) - 'a']++;
            wCnt[s.charAt(i) - 'a']++;
        }
        if (Arrays.equals(pCnt, wCnt)) res.add(0);
        for (int i = p.length(); i < s.length(); i++) {
            wCnt[s.charAt(i) - 'a']++;
            wCnt[s.charAt(i - p.length()) - 'a']--;
            if (Arrays.equals(pCnt, wCnt)) res.add(i - p.length() + 1);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0438_FindAllAnagramsInAString sol = new LC0438_FindAllAnagramsInAString();
        System.out.println(sol.findAnagrams("cbaebabacd", "abc")); // [0, 6]
    }
}
"""),
        ("LC0443_StringCompression.java", "LC0443 String Compression", """/**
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
"""),
        ("LC0451_SortCharactersByFrequency.java", "LC0451 Sort Characters By Frequency", """import java.util.*;

/**
 * Problem: 451. Sort Characters By Frequency
 * Difficulty: Medium
 * Category: Hash Table, String, Sorting, Heap, Bucket Sort
 *
 * Algorithm:
 * Count ASCII frequencies and bucket characters by count descending for linear-time construction.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0451_SortCharactersByFrequency {
    public String frequencySort(String s) {
        int[] freq = new int[128];
        for (char c : s.toCharArray()) freq[c]++;
        List<List<Character>> buckets = new ArrayList<>();
        for (int i = 0; i <= s.length(); i++) buckets.add(new ArrayList<>());
        for (int c = 0; c < 128; c++) {
            if (freq[c] > 0) buckets.get(freq[c]).add((char) c);
        }
        StringBuilder sb = new StringBuilder();
        for (int f = s.length(); f >= 1; f--) {
            for (char ch : buckets.get(f)) {
                for (int k = 0; k < f; k++) sb.append(ch);
            }
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0451_SortCharactersByFrequency sol = new LC0451_SortCharactersByFrequency();
        System.out.println(sol.frequencySort("tree"));
    }
}
""")
    ],
    5: [
        ("LC0459_RepeatedSubstringPattern.java", "LC0459 Repeated Substring Pattern", """/**
 * Problem: 459. Repeated Substring Pattern
 * Difficulty: Easy
 * Category: String, String Matching
 *
 * Algorithm:
 * A string is periodic iff it appears inside (s + s) with the first and last characters removed.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0459_RepeatedSubstringPattern {
    public boolean repeatedSubstringPattern(String s) {
        String doubled = s + s;
        return doubled.substring(1, doubled.length() - 1).contains(s);
    }

    public static void main(String[] args) {
        LC0459_RepeatedSubstringPattern sol = new LC0459_RepeatedSubstringPattern();
        System.out.println(sol.repeatedSubstringPattern("abab")); // true
    }
}
"""),
        ("LC0520_DetectCapital.java", "LC0520 Detect Capital", """/**
 * Problem: 520. Detect Capital
 * Difficulty: Easy
 * Category: String
 *
 * Algorithm:
 * Count uppercase characters; valid iff count is 0, word length, or 1 at index 0.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0520_DetectCapital {
    public boolean detectCapitalUse(String word) {
        int upper = 0;
        for (char c : word.toCharArray()) {
            if (Character.isUpperCase(c)) upper++;
        }
        return upper == 0 || upper == word.length() || (upper == 1 && Character.isUpperCase(word.charAt(0)));
    }

    public static void main(String[] args) {
        LC0520_DetectCapital sol = new LC0520_DetectCapital();
        System.out.println(sol.detectCapitalUse("Google")); // true
    }
}
"""),
        ("LC0557_ReverseWordsInAStringIII.java", "LC0557 Reverse Words in a String III", """/**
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
"""),
        ("LC0647_PalindromicSubstrings.java", "LC0647 Palindromic Substrings", """/**
 * Problem: 647. Palindromic Substrings
 * Difficulty: Medium
 * Category: String, Dynamic Programming
 *
 * Algorithm:
 * Expand around all 2N - 1 odd and even centers counting matching palindromic substrings.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC0647_PalindromicSubstrings {
    public int countSubstrings(String s) {
        int total = 0;
        for (int i = 0; i < s.length(); i++) {
            total += expand(s, i, i) + expand(s, i, i + 1);
        }
        return total;
    }

    private int expand(String s, int l, int r) {
        int cnt = 0;
        while (l >= 0 && r < s.length() && s.charAt(l--) == s.charAt(r++)) cnt++;
        return cnt;
    }

    public static void main(String[] args) {
        LC0647_PalindromicSubstrings sol = new LC0647_PalindromicSubstrings();
        System.out.println(sol.countSubstrings("aaa")); // 6
    }
}
"""),
        ("LC0680_ValidPalindromeII.java", "LC0680 Valid Palindrome II", """/**
 * Problem: 680. Valid Palindrome II
 * Difficulty: Easy
 * Category: Two Pointers, String, Greedy
 *
 * Algorithm:
 * Two pointers inward; at first mismatch verify whether skipping left or skipping right yields a palindrome.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0680_ValidPalindromeII {
    public boolean validPalindrome(String s) {
        int l = 0, r = s.length() - 1;
        while (l < r) {
            if (s.charAt(l) != s.charAt(r)) {
                return isPal(s, l + 1, r) || isPal(s, l, r - 1);
            }
            l++; r--;
        }
        return true;
    }

    private boolean isPal(String s, int l, int r) {
        while (l < r) if (s.charAt(l++) != s.charAt(r--)) return false;
        return true;
    }

    public static void main(String[] args) {
        LC0680_ValidPalindromeII sol = new LC0680_ValidPalindromeII();
        System.out.println(sol.validPalindrome("abca")); // true
    }
}
"""),
        ("LC0686_RepeatedStringMatch.java", "LC0686 Repeated String Match", """/**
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
""")
    ],
    6: [
        ("LC0767_ReorganizeString.java", "LC0767 Reorganize String", """/**
 * Problem: 767. Reorganize String
 * Difficulty: Medium
 * Category: Hash Table, String, Greedy, Sorting, Heap
 *
 * Algorithm:
 * Place the most frequent character at even indices first, then interleave remaining characters into even/odd slots.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0767_ReorganizeString {
    public String reorganizeString(String s) {
        int[] freq = new int[26];
        int maxF = 0, maxChar = 0;
        for (char c : s.toCharArray()) {
            if (++freq[c - 'a'] > maxF) { maxF = freq[c - 'a']; maxChar = c - 'a'; }
        }
        if (maxF > (s.length() + 1) / 2) return "";
        char[] res = new char[s.length()];
        int idx = 0;
        while (freq[maxChar]-- > 0) { res[idx] = (char) ('a' + maxChar); idx += 2; }
        for (int c = 0; c < 26; c++) {
            while (freq[c]-- > 0) {
                if (idx >= res.length) idx = 1;
                res[idx] = (char) ('a' + c);
                idx += 2;
            }
        }
        return new String(res);
    }

    public static void main(String[] args) {
        LC0767_ReorganizeString sol = new LC0767_ReorganizeString();
        System.out.println(sol.reorganizeString("aab")); // aba
    }
}
"""),
        ("LC0791_CustomSortString.java", "LC0791 Custom Sort String", """/**
 * Problem: 791. Custom Sort String
 * Difficulty: Medium
 * Category: Hash Table, String, Sorting
 *
 * Algorithm:
 * Count letters of s, append letters matching order first, then append all leftover letters.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0791_CustomSortString {
    public String customSortString(String order, String s) {
        int[] cnt = new int[26];
        for (char c : s.toCharArray()) cnt[c - 'a']++;
        StringBuilder sb = new StringBuilder();
        for (char c : order.toCharArray()) {
            while (cnt[c - 'a']-- > 0) sb.append(c);
        }
        for (int c = 0; c < 26; c++) {
            while (cnt[c]-- > 0) sb.append((char) ('a' + c));
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0791_CustomSortString sol = new LC0791_CustomSortString();
        System.out.println(sol.customSortString("cba", "abcd")); // cbad
    }
}
"""),
        ("LC0844_BackspaceStringCompare.java", "LC0844 Backspace String Compare", """/**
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
"""),
        ("LC0890_FindAndReplacePattern.java", "LC0890 Find and Replace Pattern", """import java.util.*;

/**
 * Problem: 890. Find and Replace Pattern
 * Difficulty: Medium
 * Category: Array, Hash Table, String
 *
 * Algorithm:
 * Verify one-to-one bijection between word characters and pattern characters per candidate.
 *
 * Time Complexity: O(N * L)
 * Space Complexity: O(L)
 */
public class LC0890_FindAndReplacePattern {
    public List<String> findAndReplacePattern(String[] words, String pattern) {
        List<String> res = new ArrayList<>();
        for (String w : words) if (matches(w, pattern)) res.add(w);
        return res;
    }

    private boolean matches(String w, String p) {
        int[] m1 = new int[26], m2 = new int[26];
        for (int i = 0; i < w.length(); i++) {
            int cw = w.charAt(i) - 'a', cp = p.charAt(i) - 'a';
            if (m1[cw] != m2[cp]) return false;
            m1[cw] = m2[cp] = i + 1;
        }
        return true;
    }

    public static void main(String[] args) {
        LC0890_FindAndReplacePattern sol = new LC0890_FindAndReplacePattern();
        System.out.println(sol.findAndReplacePattern(new String[]{"abc","deq","mee","aqq"}, "abb"));
    }
}
"""),
        ("LC0917_ReverseOnlyLetters.java", "LC0917 Reverse Only Letters", """/**
 * Problem: 917. Reverse Only Letters
 * Difficulty: Easy
 * Category: Two Pointers, String
 *
 * Algorithm:
 * Two pointers skip non-alphabetic symbols and swap alphabetic characters inward.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0917_ReverseOnlyLetters {
    public String reverseOnlyLetters(String s) {
        char[] arr = s.toCharArray();
        int l = 0, r = arr.length - 1;
        while (l < r) {
            while (l < r && !Character.isLetter(arr[l])) l++;
            while (l < r && !Character.isLetter(arr[r])) r--;
            char tmp = arr[l]; arr[l++] = arr[r]; arr[r--] = tmp;
        }
        return new String(arr);
    }

    public static void main(String[] args) {
        LC0917_ReverseOnlyLetters sol = new LC0917_ReverseOnlyLetters();
        System.out.println(sol.reverseOnlyLetters("a-bC-dEf-ghIj")); // j-Ih-gfE-dCba
    }
}
"""),
        ("LC0953_VerifyingAnAlienDictionary.java", "LC0953 Verifying an Alien Dictionary", """/**
 * Problem: 953. Verifying an Alien Dictionary
 * Difficulty: Easy
 * Category: Array, Hash Table, String
 *
 * Algorithm:
 * Map custom alphabet indices to rank[26] and verify adjacent words respect lexicographic order.
 *
 * Time Complexity: O(C)
 * Space Complexity: O(1)
 */
public class LC0953_VerifyingAnAlienDictionary {
    public boolean isAlienSorted(String[] words, String order) {
        int[] rank = new int[26];
        for (int i = 0; i < order.length(); i++) rank[order.charAt(i) - 'a'] = i;
        for (int i = 0; i < words.length - 1; i++) {
            if (!inOrder(words[i], words[i + 1], rank)) return false;
        }
        return true;
    }

    private boolean inOrder(String a, String b, int[] rank) {
        int len = Math.min(a.length(), b.length());
        for (int i = 0; i < len; i++) {
            if (a.charAt(i) != b.charAt(i)) return rank[a.charAt(i) - 'a'] < rank[b.charAt(i) - 'a'];
        }
        return a.length() <= b.length();
    }

    public static void main(String[] args) {
        LC0953_VerifyingAnAlienDictionary sol = new LC0953_VerifyingAnAlienDictionary();
        System.out.println(sol.isAlienSorted(new String[]{"hello","leetcode"}, "hlabcdefgijkmnopqrstuvwxyz"));
    }
}
""")
    ],
    7: [
        ("LC1002_FindCommonCharacters.java", "LC1002 Find Common Characters", """import java.util.*;

/**
 * Problem: 1002. Find Common Characters
 * Difficulty: Easy
 * Category: Array, Hash Table, String
 *
 * Algorithm:
 * Take coordinate-wise minimum character frequencies across every word in words.
 *
 * Time Complexity: O(N * L)
 * Space Complexity: O(1)
 */
public class LC1002_FindCommonCharacters {
    public List<String> commonChars(String[] words) {
        int[] minFreq = new int[26];
        Arrays.fill(minFreq, Integer.MAX_VALUE);
        for (String w : words) {
            int[] cur = new int[26];
            for (char c : w.toCharArray()) cur[c - 'a']++;
            for (int i = 0; i < 26; i++) minFreq[i] = Math.min(minFreq[i], cur[i]);
        }
        List<String> res = new ArrayList<>();
        for (int i = 0; i < 26; i++) {
            for (int k = 0; k < minFreq[i]; k++) res.add(String.valueOf((char) ('a' + i)));
        }
        return res;
    }

    public static void main(String[] args) {
        LC1002_FindCommonCharacters sol = new LC1002_FindCommonCharacters();
        System.out.println(sol.commonChars(new String[]{"bella","label","roller"})); // [e, l, l]
    }
}
"""),
        ("LC1047_RemoveAdjacentDuplicates.java", "LC1047 Remove All Adjacent Duplicates In String", """/**
 * Problem: 1047. Remove All Adjacent Duplicates In String
 * Difficulty: Easy
 * Category: String, Stack
 *
 * Algorithm:
 * Use StringBuilder as a character stack popping whenever top equals current character.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1047_RemoveAdjacentDuplicates {
    public String removeDuplicates(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            int len = sb.length();
            if (len > 0 && sb.charAt(len - 1) == c) sb.deleteCharAt(len - 1);
            else sb.append(c);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1047_RemoveAdjacentDuplicates sol = new LC1047_RemoveAdjacentDuplicates();
        System.out.println(sol.removeDuplicates("abbaca")); // ca
    }
}
"""),
        ("LC1071_GCDOfStrings.java", "LC1071 Greatest Common Divisor of Strings", """/**
 * Problem: 1071. Greatest Common Divisor of Strings
 * Difficulty: Easy
 * Category: Math, String
 *
 * Algorithm:
 * Common divisor exists iff str1 + str2 equals str2 + str1; prefix length is gcd(len1, len2).
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC1071_GCDOfStrings {
    public String gcdOfStrings(String str1, String str2) {
        if (!(str1 + str2).equals(str2 + str1)) return "";
        return str1.substring(0, gcd(str1.length(), str2.length()));
    }

    private int gcd(int a, int b) {
        return b == 0 ? a : gcd(b, a % b);
    }

    public static void main(String[] args) {
        LC1071_GCDOfStrings sol = new LC1071_GCDOfStrings();
        System.out.println(sol.gcdOfStrings("ABABAB", "ABAB")); // AB
    }
}
"""),
        ("LC1209_RemoveAdjacentDuplicatesII.java", "LC1209 Remove All Adjacent Duplicates in String II", """import java.util.*;

/**
 * Problem: 1209. Remove All Adjacent Duplicates in String II
 * Difficulty: Medium
 * Category: String, Stack
 *
 * Algorithm:
 * Stack of [char, runCount] pairs removing nodes when runCount reaches k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1209_RemoveAdjacentDuplicatesII {
    public String removeDuplicates(String s, int k) {
        Deque<int[]> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (!stack.isEmpty() && stack.peekLast()[0] == c) {
                if (++stack.peekLast()[1] == k) stack.pollLast();
            } else {
                stack.offerLast(new int[]{c, 1});
            }
        }
        StringBuilder sb = new StringBuilder();
        for (int[] p : stack) {
            for (int i = 0; i < p[1]; i++) sb.append((char) p[0]);
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1209_RemoveAdjacentDuplicatesII sol = new LC1209_RemoveAdjacentDuplicatesII();
        System.out.println(sol.removeDuplicates("deeedbbcccbdaa", 3)); // aa
    }
}
"""),
        ("LC1456_MaxVowelsInSubstring.java", "LC1456 Maximum Number of Vowels in a Substring of Given Length", """/**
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
"""),
        ("LC1657_DetermineIfTwoStringsAreClose.java", "LC1657 Determine if Two Strings Are Close", """import java.util.*;

/**
 * Problem: 1657. Determine if Two Strings Are Close
 * Difficulty: Medium
 * Category: Hash Table, String, Sorting, Counting
 *
 * Algorithm:
 * Strings are close iff they share identical distinct letter sets and identical sorted frequency multisets.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1657_DetermineIfTwoStringsAreClose {
    public boolean closeStrings(String word1, String word2) {
        if (word1.length() != word2.length()) return false;
        int[] f1 = new int[26], f2 = new int[26];
        for (char c : word1.toCharArray()) f1[c - 'a']++;
        for (char c : word2.toCharArray()) f2[c - 'a']++;
        for (int i = 0; i < 26; i++) {
            if ((f1[i] == 0) != (f2[i] == 0)) return false;
        }
        Arrays.sort(f1);
        Arrays.sort(f2);
        return Arrays.equals(f1, f2);
    }

    public static void main(String[] args) {
        LC1657_DetermineIfTwoStringsAreClose sol = new LC1657_DetermineIfTwoStringsAreClose();
        System.out.println(sol.closeStrings("cabbba", "abbccc")); // true
    }
}
""")
    ]
}

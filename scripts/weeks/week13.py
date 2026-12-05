WEEK_NUM = 13
WEEK_THEME = "Backtracking, Divide & Conquer & Bit Manipulation"

DAYS = {
    1: [
        ("LC0089_GrayCode.java", "LC0089 Gray Code", """import java.util.*;

/**
 * Problem: 89. Gray Code
 * Difficulty: Medium
 * Category: Math, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * Direct binary-to-Gray conversion i ^ (i >> 1) for i in [0, 2^n - 1].
 *
 * Time Complexity: O(2^N)
 * Space Complexity: O(2^N)
 */
public class LC0089_GrayCode {
    public List<Integer> grayCode(int n) {
        List<Integer> res = new ArrayList<>();
        int total = 1 << n;
        for (int i = 0; i < total; i++) res.add(i ^ (i >> 1));
        return res;
    }

    public static void main(String[] args) {
        LC0089_GrayCode sol = new LC0089_GrayCode();
        System.out.println(sol.grayCode(2)); // [0, 1, 3, 2]
    }
}
"""),
        ("LC0166_FractionRecurringDecimal.java", "LC0166 Fraction to Recurring Decimal", """import java.util.*;

/**
 * Problem: 166. Fraction to Recurring Decimal
 * Difficulty: Medium
 * Category: Hash Table, Math, String
 *
 * Algorithm:
 * Long division recording remainder -> string position in HashMap to detect and parenthesize repeating cycle.
 *
 * Time Complexity: O(D)
 * Space Complexity: O(D)
 */
public class LC0166_FractionRecurringDecimal {
    public String fractionToDecimal(int numerator, int denominator) {
        if (numerator == 0) return "0";
        StringBuilder sb = new StringBuilder();
        if ((numerator < 0) ^ (denominator < 0)) sb.append('-');
        long num = Math.abs((long) numerator), den = Math.abs((long) denominator);
        sb.append(num / den);
        long rem = num % den;
        if (rem == 0) return sb.toString();
        sb.append('.');
        Map<Long, Integer> seen = new HashMap<>();
        while (rem != 0) {
            if (seen.containsKey(rem)) {
                sb.insert((int) seen.get(rem), "(").append(')');
                break;
            }
            seen.put(rem, sb.length());
            rem *= 10;
            sb.append(rem / den);
            rem %= den;
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0166_FractionRecurringDecimal sol = new LC0166_FractionRecurringDecimal();
        System.out.println(sol.fractionToDecimal(4, 333)); // 0.(012)
    }
}
"""),
        ("LC0201_BitwiseANDNumbersRange.java", "LC0201 Bitwise AND of Numbers Range", """/**
 * Problem: 201. Bitwise AND of Numbers Range
 * Difficulty: Medium
 * Category: Bit Manipulation
 *
 * Algorithm:
 * Bitwise AND of [left, right] equals their common binary prefix found by right-shifting until left == right.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0201_BitwiseANDNumbersRange {
    public int rangeBitwiseAnd(int left, int right) {
        int shifts = 0;
        while (left < right) { left >>= 1; right >>= 1; shifts++; }
        return left << shifts;
    }

    public static void main(String[] args) {
        LC0201_BitwiseANDNumbersRange sol = new LC0201_BitwiseANDNumbersRange();
        System.out.println(sol.rangeBitwiseAnd(5, 7)); // 4
    }
}
"""),
        ("LC0216_CombinationSumIII.java", "LC0216 Combination Sum III", """import java.util.*;

/**
 * Problem: 216. Combination Sum III
 * Difficulty: Medium
 * Category: Array, Backtracking
 *
 * Algorithm:
 * Backtrack over digits 1..9 collecting distinct k-element subsets summing exactly to n.
 *
 * Time Complexity: O(C(9, K))
 * Space Complexity: O(K)
 */
public class LC0216_CombinationSumIII {
    public List<List<Integer>> combinationSum3(int k, int n) {
        List<List<Integer>> res = new ArrayList<>();
        dfs(1, k, n, new ArrayList<>(), res);
        return res;
    }

    private void dfs(int start, int k, int rem, List<Integer> cur, List<List<Integer>> res) {
        if (cur.size() == k) { if (rem == 0) res.add(new ArrayList<>(cur)); return; }
        for (int d = start; d <= 9 && d <= rem; d++) {
            cur.add(d);
            dfs(d + 1, k, rem - d, cur, res);
            cur.remove(cur.size() - 1);
        }
    }

    public static void main(String[] args) {
        LC0216_CombinationSumIII sol = new LC0216_CombinationSumIII();
        System.out.println(sol.combinationSum3(3, 9));
    }
}
"""),
        ("LC0241_DifferentWaysAddParentheses.java", "LC0241 Different Ways to Add Parentheses", """import java.util.*;

/**
 * Problem: 241. Different Ways to Add Parentheses
 * Difficulty: Medium
 * Category: Math, String, Dynamic Programming, Divide and Conquer, Memoization
 *
 * Algorithm:
 * Divide and conquer splitting expression around every operator '+', '-', '*' and taking Cartesian combination.
 *
 * Time Complexity: O(2^N)
 * Space Complexity: O(2^N)
 */
public class LC0241_DifferentWaysAddParentheses {
    private final Map<String, List<Integer>> memo = new HashMap<>();

    public List<Integer> diffWaysToCompute(String expression) {
        if (memo.containsKey(expression)) return memo.get(expression);
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < expression.length(); i++) {
            char c = expression.charAt(i);
            if (c == '+' || c == '-' || c == '*') {
                List<Integer> left = diffWaysToCompute(expression.substring(0, i));
                List<Integer> right = diffWaysToCompute(expression.substring(i + 1));
                for (int a : left) {
                    for (int b : right) {
                        res.add(c == '+' ? a + b : (c == '-' ? a - b : a * b));
                    }
                }
            }
        }
        if (res.isEmpty()) res.add(Integer.parseInt(expression));
        memo.put(expression, res);
        return res;
    }

    public static void main(String[] args) {
        LC0241_DifferentWaysAddParentheses sol = new LC0241_DifferentWaysAddParentheses();
        System.out.println(sol.diffWaysToCompute("2*3-4*5"));
    }
}
"""),
        ("LC0263_UglyNumber.java", "LC0263 Ugly Number", """/**
 * Problem: 263. Ugly Number
 * Difficulty: Easy
 * Category: Math
 *
 * Algorithm:
 * Repeatedly divide positive integer n by prime factors 2, 3, and 5; ugly iff remainder reaches 1.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0263_UglyNumber {
    public boolean isUgly(int n) {
        if (n <= 0) return false;
        for (int p : new int[]{2, 3, 5}) {
            while (n % p == 0) n /= p;
        }
        return n == 1;
    }

    public static void main(String[] args) {
        LC0263_UglyNumber sol = new LC0263_UglyNumber();
        System.out.println(sol.isUgly(14)); // false
        System.out.println(sol.isUgly(6));  // true
    }
}
""")
    ],
    2: [
        ("LC0282_ExpressionAddOperators.java", "LC0282 Expression Add Operators", """import java.util.*;

/**
 * Problem: 282. Expression Add Operators
 * Difficulty: Hard
 * Category: Math, String, Backtracking
 *
 * Algorithm:
 * Backtracking partitioning operand slices (guarding leading zeros) and keeping deferred last product for '*' precedence.
 *
 * Time Complexity: O(4^N)
 * Space Complexity: O(N)
 */
public class LC0282_ExpressionAddOperators {
    public List<String> addOperators(String num, int target) {
        List<String> res = new ArrayList<>();
        dfs(num, target, 0, 0L, 0L, "", res);
        return res;
    }

    private void dfs(String num, int target, int idx, long eval, long mult, String expr, List<String> res) {
        if (idx == num.length()) {
            if (eval == target) res.add(expr);
            return;
        }
        for (int end = idx; end < num.length(); end++) {
            if (end > idx && num.charAt(idx) == '0') break;
            long val = Long.parseLong(num.substring(idx, end + 1));
            String tok = num.substring(idx, end + 1);
            if (idx == 0) {
                dfs(num, target, end + 1, val, val, tok, res);
            } else {
                dfs(num, target, end + 1, eval + val, val, expr + "+" + tok, res);
                dfs(num, target, end + 1, eval - val, -val, expr + "-" + tok, res);
                dfs(num, target, end + 1, eval - mult + mult * val, mult * val, expr + "*" + tok, res);
            }
        }
    }

    public static void main(String[] args) {
        LC0282_ExpressionAddOperators sol = new LC0282_ExpressionAddOperators();
        System.out.println(sol.addOperators("123", 6)); // [1+2+3, 1*2*3]
    }
}
"""),
        ("LC0301_RemoveInvalidParentheses.java", "LC0301 Remove Invalid Parentheses", """import java.util.*;

/**
 * Problem: 301. Remove Invalid Parentheses
 * Difficulty: Hard
 * Category: String, Backtracking, Breadth-First Search
 *
 * Algorithm:
 * Level-by-level BFS deleting one parenthesis at a time until the first valid level is discovered.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(2^N)
 */
public class LC0301_RemoveInvalidParentheses {
    public List<String> removeInvalidParentheses(String s) {
        List<String> res = new ArrayList<>();
        Set<String> vis = new HashSet<>();
        Queue<String> q = new LinkedList<>();
        q.offer(s); vis.add(s);
        boolean found = false;
        while (!q.isEmpty() && !found) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                String cur = q.poll();
                if (isValid(cur)) { res.add(cur); found = true; }
                if (found) continue;
                for (int j = 0; j < cur.length(); j++) {
                    char c = cur.charAt(j);
                    if (c != '(' && c != ')') continue;
                    String next = cur.substring(0, j) + cur.substring(j + 1);
                    if (vis.add(next)) q.offer(next);
                }
            }
        }
        return res;
    }

    private boolean isValid(String s) {
        int bal = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') bal++;
            else if (c == ')' && --bal < 0) return false;
        }
        return bal == 0;
    }

    public static void main(String[] args) {
        LC0301_RemoveInvalidParentheses sol = new LC0301_RemoveInvalidParentheses();
        System.out.println(sol.removeInvalidParentheses("()())()"));
    }
}
"""),
        ("LC0306_AdditiveNumber.java", "LC0306 Additive Number", """/**
 * Problem: 306. Additive Number
 * Difficulty: Medium
 * Category: String, Backtracking
 *
 * Algorithm:
 * Enumerate first two numbers (no leading zeros) using BigInteger-free long / string addition, then verify Fibonacci sequence to end.
 *
 * Time Complexity: O(N^3)
 * Space Complexity: O(N)
 */
public class LC0306_AdditiveNumber {
    public boolean isAdditiveNumber(String num) {
        int n = num.length();
        for (int i = 1; i <= n / 2; i++) {
            if (num.charAt(0) == '0' && i > 1) break;
            for (int j = 1; Math.max(i, j) <= n - i - j; j++) {
                if (num.charAt(i) == '0' && j > 1) break;
                if (check(num.substring(0, i), num.substring(i, i + j), num, i + j)) return true;
            }
        }
        return false;
    }

    private boolean check(String a, String b, String num, int idx) {
        while (idx < num.length()) {
            String sum = addStr(a, b);
            if (!num.startsWith(sum, idx)) return false;
            idx += sum.length();
            a = b; b = sum;
        }
        return true;
    }

    private String addStr(String a, String b) {
        StringBuilder sb = new StringBuilder();
        int i = a.length() - 1, j = b.length() - 1, c = 0;
        while (i >= 0 || j >= 0 || c > 0) {
            int s = c + (i >= 0 ? a.charAt(i--) - '0' : 0) + (j >= 0 ? b.charAt(j--) - '0' : 0);
            sb.append(s % 10); c = s / 10;
        }
        return sb.reverse().toString();
    }

    public static void main(String[] args) {
        LC0306_AdditiveNumber sol = new LC0306_AdditiveNumber();
        System.out.println(sol.isAdditiveNumber("199100199")); // true
    }
}
"""),
        ("LC0318_MaxProductOfWordLengths.java", "LC0318 Maximum Product of Word Lengths", """/**
 * Problem: 318. Maximum Product of Word Lengths
 * Difficulty: Medium
 * Category: Array, String, Bit Manipulation
 *
 * Algorithm:
 * Encode each word's letter set into a 26-bit integer mask; disjoint masks satisfy (mask[i] & mask[j]) == 0.
 *
 * Time Complexity: O(N^2 + L)
 * Space Complexity: O(N)
 */
public class LC0318_MaxProductOfWordLengths {
    public int maxProduct(String[] words) {
        int n = words.length;
        int[] masks = new int[n];
        for (int i = 0; i < n; i++) {
            for (char c : words[i].toCharArray()) masks[i] |= 1 << (c - 'a');
        }
        int best = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if ((masks[i] & masks[j]) == 0) best = Math.max(best, words[i].length() * words[j].length());
            }
        }
        return best;
    }

    public static void main(String[] args) {
        LC0318_MaxProductOfWordLengths sol = new LC0318_MaxProductOfWordLengths();
        System.out.println(sol.maxProduct(new String[]{"abcw","baz","foo","bar","xtfn","abcdef"})); // 16
    }
}
"""),
        ("LC0320_GeneralizedAbbreviation.java", "LC0320 Generalized Abbreviation", """import java.util.*;

/**
 * Problem: 320. Generalized Abbreviation
 * Difficulty: Medium
 * Category: String, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * Binary backtracking branching on each character to either increment abbreviation count or flush count and emit char.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0320_GeneralizedAbbreviation {
    public List<String> generateAbbreviations(String word) {
        List<String> res = new ArrayList<>();
        dfs(word, 0, 0, new StringBuilder(), res);
        return res;
    }

    private void dfs(String w, int idx, int count, StringBuilder sb, List<String> res) {
        int len = sb.length();
        if (idx == w.length()) {
            if (count > 0) sb.append(count);
            res.add(sb.toString());
        } else {
            dfs(w, idx + 1, count + 1, sb, res);
            if (count > 0) sb.append(count);
            sb.append(w.charAt(idx));
            dfs(w, idx + 1, 0, sb, res);
        }
        sb.setLength(len);
    }

    public static void main(String[] args) {
        LC0320_GeneralizedAbbreviation sol = new LC0320_GeneralizedAbbreviation();
        System.out.println(sol.generateAbbreviations("word").size()); // 16
    }
}
"""),
        ("LC0342_PowerOfFour.java", "LC0342 Power of Four", """/**
 * Problem: 342. Power of Four
 * Difficulty: Easy
 * Category: Math, Bit Manipulation, Recursion
 *
 * Algorithm:
 * Verify positive power of two (n & (n - 1)) == 0 with single set bit lying exclusively at an even bit mask 0x55555555.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0342_PowerOfFour {
    public boolean isPowerOfFour(int n) {
        return n > 0 && (n & (n - 1)) == 0 && (n & 0x55555555) != 0;
    }

    public static void main(String[] args) {
        LC0342_PowerOfFour sol = new LC0342_PowerOfFour();
        System.out.println(sol.isPowerOfFour(16)); // true
        System.out.println(sol.isPowerOfFour(8));  // false
    }
}
""")
    ],
    3: [
        ("LC0386_LexicographicalNumbers.java", "LC0386 Lexicographical Numbers", """import java.util.*;

/**
 * Problem: 386. Lexicographical Numbers
 * Difficulty: Medium
 * Category: Depth-First Search, Trie
 *
 * Algorithm:
 * Iterative O(1)-space 10-ary tree walk multiplying by 10 when <= n, otherwise dividing trailing 9s and incrementing.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0386_LexicographicalNumbers {
    public List<Integer> lexicalOrder(int n) {
        List<Integer> res = new ArrayList<>();
        int cur = 1;
        for (int i = 0; i < n; i++) {
            res.add(cur);
            if (cur * 10 <= n) cur *= 10;
            else {
                while (cur % 10 == 9 || cur + 1 > n) cur /= 10;
                cur++;
            }
        }
        return res;
    }

    public static void main(String[] args) {
        LC0386_LexicographicalNumbers sol = new LC0386_LexicographicalNumbers();
        System.out.println(sol.lexicalOrder(13));
    }
}
"""),
        ("LC0393_UTF8Validation.java", "LC0393 UTF-8 Validation", """/**
 * Problem: 393. UTF-8 Validation
 * Difficulty: Medium
 * Category: Array, Bit Manipulation
 *
 * Algorithm:
 * Track expected continuation byte count from leading byte bit prefixes validating 10xxxxxx tails.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0393_UTF8Validation {
    public boolean validUtf8(int[] data) {
        int rem = 0;
        for (int b : data) {
            if (rem == 0) {
                if ((b >> 5) == 0b110) rem = 1;
                else if ((b >> 4) == 0b1110) rem = 2;
                else if ((b >> 3) == 0b11110) rem = 3;
                else if ((b >> 7) != 0) return false;
            } else {
                if ((b >> 6) != 0b10) return false;
                rem--;
            }
        }
        return rem == 0;
    }

    public static void main(String[] args) {
        LC0393_UTF8Validation sol = new LC0393_UTF8Validation();
        System.out.println(sol.validUtf8(new int[]{197, 130, 1})); // true
    }
}
"""),
        ("LC0397_IntegerReplacement.java", "LC0397 Integer Replacement", """/**
 * Problem: 397. Integer Replacement
 * Difficulty: Medium
 * Category: Dynamic Programming, Greedy, Bit Manipulation
 *
 * Algorithm:
 * Use long n to avoid overflow; halve even numbers and pick +/- 1 on odd numbers to clear bit 1 (except n == 3).
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0397_IntegerReplacement {
    public int integerReplacement(int n) {
        long x = n;
        int steps = 0;
        while (x > 1) {
            if ((x & 1) == 0) x >>= 1;
            else if (x == 3 || (x & 3) == 1) x--;
            else x++;
            steps++;
        }
        return steps;
    }

    public static void main(String[] args) {
        LC0397_IntegerReplacement sol = new LC0397_IntegerReplacement();
        System.out.println(sol.integerReplacement(8)); // 3
        System.out.println(sol.integerReplacement(7)); // 4
    }
}
"""),
        ("LC0401_BinaryWatch.java", "LC0401 Binary Watch", """import java.util.*;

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
"""),
        ("LC0461_HammingDistance.java", "LC0461 Hamming Distance", """/**
 * Problem: 461. Hamming Distance
 * Difficulty: Easy
 * Category: Bit Manipulation
 *
 * Algorithm:
 * Compute population count of x ^ y using Integer.bitCount.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0461_HammingDistance {
    public int hammingDistance(int x, int y) {
        return Integer.bitCount(x ^ y);
    }

    public static void main(String[] args) {
        LC0461_HammingDistance sol = new LC0461_HammingDistance();
        System.out.println(sol.hammingDistance(1, 4)); // 2
    }
}
"""),
        ("LC0473_MatchsticksToSquare.java", "LC0473 Matchsticks to Square", """import java.util.*;

/**
 * Problem: 473. Matchsticks to Square
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Backtracking, Bit Manipulation, Bitmask
 *
 * Algorithm:
 * Sort matchsticks descending and backtrack placement into 4 equal side buckets pruning identical failed buckets.
 *
 * Time Complexity: O(4^N)
 * Space Complexity: O(N)
 */
public class LC0473_MatchsticksToSquare {
    public boolean makesquare(int[] matchsticks) {
        int sum = 0;
        for (int m : matchsticks) sum += m;
        if (sum % 4 != 0) return false;
        Arrays.sort(matchsticks);
        int side = sum / 4;
        if (matchsticks[matchsticks.length - 1] > side) return false;
        return dfs(matchsticks, matchsticks.length - 1, new int[4], side);
    }

    private boolean dfs(int[] m, int idx, int[] sides, int target) {
        if (idx < 0) return true;
        for (int i = 0; i < 4; i++) {
            if (sides[i] + m[idx] <= target) {
                sides[i] += m[idx];
                if (dfs(m, idx - 1, sides, target)) return true;
                sides[i] -= m[idx];
            }
            if (sides[i] == 0) break;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0473_MatchsticksToSquare sol = new LC0473_MatchsticksToSquare();
        System.out.println(sol.makesquare(new int[]{1, 1, 2, 2, 2})); // true
    }
}
""")
    ],
    4: [
        ("LC0476_NumberComplement.java", "LC0476 Number Complement", """/**
 * Problem: 476. Number Complement
 * Difficulty: Easy
 * Category: Bit Manipulation
 *
 * Algorithm:
 * Construct all-ones mask spanning highest set bit via Integer.highestOneBit(num) and XOR with num.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0476_NumberComplement {
    public int findComplement(int num) {
        int mask = (Integer.highestOneBit(num) << 1) - 1;
        return num ^ mask;
    }

    public static void main(String[] args) {
        LC0476_NumberComplement sol = new LC0476_NumberComplement();
        System.out.println(sol.findComplement(5)); // 2
    }
}
"""),
        ("LC0477_TotalHammingDistance.java", "LC0477 Total Hamming Distance", """/**
 * Problem: 477. Total Hamming Distance
 * Difficulty: Medium
 * Category: Array, Math, Bit Manipulation
 *
 * Algorithm:
 * Bit-by-bit count of ones c contributes c * (n - c) pairwise bit differences across 32 positions.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0477_TotalHammingDistance {
    public int totalHammingDistance(int[] nums) {
        int total = 0, n = nums.length;
        for (int b = 0; b < 32; b++) {
            int ones = 0;
            for (int x : nums) ones += (x >> b) & 1;
            total += ones * (n - ones);
        }
        return total;
    }

    public static void main(String[] args) {
        LC0477_TotalHammingDistance sol = new LC0477_TotalHammingDistance();
        System.out.println(sol.totalHammingDistance(new int[]{4, 14, 2})); // 6
    }
}
"""),
        ("LC0491_NondecreasingSubsequences.java", "LC0491 Non-decreasing Subsequences", """import java.util.*;

/**
 * Problem: 491. Non-decreasing Subsequences
 * Difficulty: Medium
 * Category: Array, Hash Table, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * DFS backtracking enforcing non-decreasing order and local level HashSet deduplication.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0491_NondecreasingSubsequences {
    public List<List<Integer>> findSubsequences(int[] nums) {
        List<List<Integer>> res = new ArrayList<>();
        dfs(nums, 0, new ArrayList<>(), res);
        return res;
    }

    private void dfs(int[] nums, int start, List<Integer> cur, List<List<Integer>> res) {
        if (cur.size() >= 2) res.add(new ArrayList<>(cur));
        Set<Integer> used = new HashSet<>();
        for (int i = start; i < nums.length; i++) {
            if ((!cur.isEmpty() && nums[i] < cur.get(cur.size() - 1)) || !used.add(nums[i])) continue;
            cur.add(nums[i]);
            dfs(nums, i + 1, cur, res);
            cur.remove(cur.size() - 1);
        }
    }

    public static void main(String[] args) {
        LC0491_NondecreasingSubsequences sol = new LC0491_NondecreasingSubsequences();
        System.out.println(sol.findSubsequences(new int[]{4, 6, 7, 7}).size()); // 8
    }
}
"""),
        ("LC0526_BeautifulArrangement.java", "LC0526 Beautiful Arrangement", """/**
 * Problem: 526. Beautiful Arrangement
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Backtracking, Bit Manipulation, Bitmask
 *
 * Algorithm:
 * Bitmask DP over assigned positions counting permutations where val % pos == 0 or pos % val == 0.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(2^N)
 */
public class LC0526_BeautifulArrangement {
    public int countArrangement(int n) {
        int[] dp = new int[1 << n];
        dp[0] = 1;
        for (int mask = 0; mask < (1 << n); mask++) {
            int pos = Integer.bitCount(mask) + 1;
            for (int v = 1; v <= n; v++) {
                int bit = 1 << (v - 1);
                if ((mask & bit) == 0 && (v % pos == 0 || pos % v == 0)) {
                    dp[mask | bit] += dp[mask];
                }
            }
        }
        return dp[(1 << n) - 1];
    }

    public static void main(String[] args) {
        LC0526_BeautifulArrangement sol = new LC0526_BeautifulArrangement();
        System.out.println(sol.countArrangement(2)); // 2
    }
}
"""),
        ("LC0679_24Game.java", "LC0679 24 Game", """import java.util.*;

/**
 * Problem: 679. 24 Game
 * Difficulty: Hard
 * Category: Array, Math, Backtracking
 *
 * Algorithm:
 * Pairwise floating-point backtracking reducing list size from 4 down to 1 checking |x - 24| < 1e-6.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0679_24Game {
    public boolean judgePoint24(int[] cards) {
        List<Double> nums = new ArrayList<>();
        for (int c : cards) nums.add((double) c);
        return solve(nums);
    }

    private boolean solve(List<Double> nums) {
        if (nums.size() == 1) return Math.abs(nums.get(0) - 24.0) < 1e-6;
        for (int i = 0; i < nums.size(); i++) {
            for (int j = i + 1; j < nums.size(); j++) {
                List<Double> next = new ArrayList<>();
                for (int k = 0; k < nums.size(); k++) if (k != i && k != j) next.add(nums.get(k));
                double a = nums.get(i), b = nums.get(j);
                List<Double> cands = new ArrayList<>(Arrays.asList(a + b, a - b, b - a, a * b));
                if (Math.abs(b) > 1e-6) cands.add(a / b);
                if (Math.abs(a) > 1e-6) cands.add(b / a);
                for (double val : cands) {
                    next.add(val);
                    if (solve(next)) return true;
                    next.remove(next.size() - 1);
                }
            }
        }
        return false;
    }

    public static void main(String[] args) {
        LC0679_24Game sol = new LC0679_24Game();
        System.out.println(sol.judgePoint24(new int[]{4, 1, 8, 7})); // true
    }
}
"""),
        ("LC0691_StickersToSpellWord.java", "LC0691 Stickers to Spell Word", """import java.util.*;

/**
 * Problem: 691. Stickers to Spell Word
 * Difficulty: Hard
 * Category: Array, String, Dynamic Programming, Backtracking, Bitmask
 *
 * Algorithm:
 * BFS / Bitmask DP over covered character indices applying stickers covering the lowest missing character first.
 *
 * Time Complexity: O(2^T * N * L)
 * Space Complexity: O(2^T)
 */
public class LC0691_StickersToSpellWord {
    public int minStickers(String[] stickers, String target) {
        int m = target.length(), full = (1 << m) - 1;
        int[][] stCounts = new int[stickers.length][26];
        for (int i = 0; i < stickers.length; i++)
            for (char c : stickers[i].toCharArray()) stCounts[i][c - 'a']++;
        int[] dp = new int[1 << m];
        Arrays.fill(dp, -1); dp[0] = 0;
        for (int mask = 0; mask < full; mask++) {
            if (dp[mask] == -1) continue;
            int firstMissing = 0;
            while (((mask >> firstMissing) & 1) == 1) firstMissing++;
            char need = target.charAt(firstMissing);
            for (int[] sc : stCounts) {
                if (sc[need - 'a'] == 0) continue;
                int[] avail = sc.clone();
                int nextMask = mask;
                for (int j = 0; j < m; j++) {
                    if (((nextMask >> j) & 1) == 0 && avail[target.charAt(j) - 'a'] > 0) {
                        avail[target.charAt(j) - 'a']--;
                        nextMask |= 1 << j;
                    }
                }
                if (dp[nextMask] == -1 || dp[mask] + 1 < dp[nextMask]) dp[nextMask] = dp[mask] + 1;
            }
        }
        return dp[full];
    }

    public static void main(String[] args) {
        LC0691_StickersToSpellWord sol = new LC0691_StickersToSpellWord();
        System.out.println(sol.minStickers(new String[]{"with","example","science"}, "thehat")); // 3
    }
}
""")
    ],
    5: [
        ("LC0784_LetterCasePermutation.java", "LC0784 Letter Case Permutation", """import java.util.*;

/**
 * Problem: 784. Letter Case Permutation
 * Difficulty: Medium
 * Category: String, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * DFS branching lowercase/uppercase via bit toggle (c ^= 32) on alphabetic characters.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC0784_LetterCasePermutation {
    public List<String> letterCasePermutation(String s) {
        List<String> res = new ArrayList<>();
        dfs(s.toCharArray(), 0, res);
        return res;
    }

    private void dfs(char[] arr, int idx, List<String> res) {
        if (idx == arr.length) { res.add(new String(arr)); return; }
        dfs(arr, idx + 1, res);
        if (Character.isLetter(arr[idx])) {
            arr[idx] ^= 32;
            dfs(arr, idx + 1, res);
            arr[idx] ^= 32;
        }
    }

    public static void main(String[] args) {
        LC0784_LetterCasePermutation sol = new LC0784_LetterCasePermutation();
        System.out.println(sol.letterCasePermutation("a1b2"));
    }
}
"""),
        ("LC0898_BitwiseORsOfSubarrays.java", "LC0898 Bitwise ORs of Subarrays", """import java.util.*;

/**
 * Problem: 898. Bitwise ORs of Subarrays
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Bit Manipulation
 *
 * Algorithm:
 * Maintain frontier set of subarray ORs ending at index i (bounded by <= 32 distinct monotone values).
 *
 * Time Complexity: O(N log W)
 * Space Complexity: O(N log W)
 */
public class LC0898_BitwiseORsOfSubarrays {
    public int subarrayBitwiseORs(int[] arr) {
        Set<Integer> all = new HashSet<>(), cur = new HashSet<>();
        for (int x : arr) {
            Set<Integer> next = new HashSet<>();
            next.add(x);
            for (int v : cur) next.add(v | x);
            all.addAll(next);
            cur = next;
        }
        return all.size();
    }

    public static void main(String[] args) {
        LC0898_BitwiseORsOfSubarrays sol = new LC0898_BitwiseORsOfSubarrays();
        System.out.println(sol.subarrayBitwiseORs(new int[]{1, 1, 2})); // 3
    }
}
"""),
        ("LC0980_UniquePathsIII.java", "LC0980 Unique Paths III", """/**
 * Problem: 980. Unique Paths III
 * Difficulty: Hard
 * Category: Array, Backtracking, Bit Manipulation, Matrix
 *
 * Algorithm:
 * Backtracking Hamiltonian walk from start square 1 counting paths reaching end 2 having visited all empty squares.
 *
 * Time Complexity: O(3^(M*N))
 * Space Complexity: O(M * N)
 */
public class LC0980_UniquePathsIII {
    public int uniquePathsIII(int[][] grid) {
        int sr = 0, sc = 0, walkables = 1;
        for (int r = 0; r < grid.length; r++) {
            for (int c = 0; c < grid[0].length; c++) {
                if (grid[r][c] == 1) { sr = r; sc = c; }
                else if (grid[r][c] == 0) walkables++;
            }
        }
        return dfs(grid, sr, sc, walkables);
    }

    private int dfs(int[][] g, int r, int c, int rem) {
        if (r < 0 || r >= g.length || c < 0 || c >= g[0].length || g[r][c] == -1) return 0;
        if (g[r][c] == 2) return rem == 0 ? 1 : 0;
        int orig = g[r][c];
        g[r][c] = -1;
        int total = dfs(g, r + 1, c, rem - 1) + dfs(g, r - 1, c, rem - 1) + dfs(g, r, c + 1, rem - 1) + dfs(g, r, c - 1, rem - 1);
        g[r][c] = orig;
        return total;
    }

    public static void main(String[] args) {
        LC0980_UniquePathsIII sol = new LC0980_UniquePathsIII();
        System.out.println(sol.uniquePathsIII(new int[][]{{1,0,0,0},{0,0,0,0},{0,0,2,-1}})); // 2
    }
}
"""),
        ("LC1079_LetterTilePossibilities.java", "LC1079 Letter Tile Possibilities", """/**
 * Problem: 1079. Letter Tile Possibilities
 * Difficulty: Medium
 * Category: Hash Table, String, Backtracking, Counting
 *
 * Algorithm:
 * DFS over 26-bucket character inventory picking any available distinct letter at each recursion depth.
 *
 * Time Complexity: O(N!)
 * Space Complexity: O(N)
 */
public class LC1079_LetterTilePossibilities {
    public int numTilePossibilities(String tiles) {
        int[] freq = new int[26];
        for (char c : tiles.toCharArray()) freq[c - 'A']++;
        return dfs(freq);
    }

    private int dfs(int[] freq) {
        int count = 0;
        for (int i = 0; i < 26; i++) {
            if (freq[i] > 0) {
                freq[i]--;
                count += 1 + dfs(freq);
                freq[i]++;
            }
        }
        return count;
    }

    public static void main(String[] args) {
        LC1079_LetterTilePossibilities sol = new LC1079_LetterTilePossibilities();
        System.out.println(sol.numTilePossibilities("AAB")); // 8
    }
}
"""),
        ("LC1239_MaxLengthConcatUniqueChars.java", "LC1239 Maximum Length of a Concatenated String with Unique Characters", """import java.util.*;

/**
 * Problem: 1239. Maximum Length of a Concatenated String with Unique Characters
 * Difficulty: Medium
 * Category: Array, String, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * Filter valid unique-character words to 26-bit masks and backtrack disjoint bitmask combinations maximizing length.
 *
 * Time Complexity: O(2^N)
 * Space Complexity: O(N)
 */
public class LC1239_MaxLengthConcatUniqueChars {
    public int maxLength(List<String> arr) {
        List<Integer> masks = new ArrayList<>();
        masks.add(0);
        int best = 0;
        for (String s : arr) {
            int mask = 0; boolean dup = false;
            for (char c : s.toCharArray()) {
                int bit = 1 << (c - 'a');
                if ((mask & bit) != 0) { dup = true; break; }
                mask |= bit;
            }
            if (dup) continue;
            int curSize = masks.size();
            for (int i = 0; i < curSize; i++) {
                int m = masks.get(i);
                if ((m & mask) == 0) {
                    int combined = m | mask;
                    masks.add(combined);
                    best = Math.max(best, Integer.bitCount(combined));
                }
            }
        }
        return best;
    }

    public static void main(String[] args) {
        LC1239_MaxLengthConcatUniqueChars sol = new LC1239_MaxLengthConcatUniqueChars();
        System.out.println(sol.maxLength(Arrays.asList("un","iq","ue"))); // 4
    }
}
"""),
        ("LC1255_MaxScoreWordsFormedByLetters.java", "LC1255 Maximum Score Words Formed by Letters", """/**
 * Problem: 1255. Maximum Score Words Formed by Letters
 * Difficulty: Hard
 * Category: Array, String, Dynamic Programming, Backtracking, Bit Manipulation
 *
 * Algorithm:
 * Backtracking over subset of words tracking available character inventory and picking highest valid word score sum.
 *
 * Time Complexity: O(2^W * L)
 * Space Complexity: O(W)
 */
public class LC1255_MaxScoreWordsFormedByLetters {
    public int maxScoreWords(String[] words, char[] letters, int[] score) {
        int[] avail = new int[26];
        for (char c : letters) avail[c - 'a']++;
        return dfs(words, 0, avail, score);
    }

    private int dfs(String[] words, int idx, int[] avail, int[] score) {
        if (idx == words.length) return 0;
        int skip = dfs(words, idx + 1, avail, score);
        int gain = 0; boolean ok = true;
        for (char c : words[idx].toCharArray()) {
            if (--avail[c - 'a'] < 0) ok = false;
            gain += score[c - 'a'];
        }
        int take = ok ? gain + dfs(words, idx + 1, avail, score) : 0;
        for (char c : words[idx].toCharArray()) avail[c - 'a']++;
        return Math.max(skip, take);
    }

    public static void main(String[] args) {
        LC1255_MaxScoreWordsFormedByLetters sol = new LC1255_MaxScoreWordsFormedByLetters();
        int[] sc = {1,0,9,5,0,0,3,0,0,0,0,0,0,0,2,0,0,0,0,0,0,0,0,0,0,0};
        System.out.println(sol.maxScoreWords(new String[]{"dog","cat","dad","good"}, new char[]{'a','a','c','d','d','d','g','o','o'}, sc)); // 23
    }
}
""")
    ],
    6: [
        ("LC1310_XORQueriesOfASubarray.java", "LC1310 XOR Queries of a Subarray", """import java.util.*;

/**
 * Problem: 1310. XOR Queries of a Subarray
 * Difficulty: Medium
 * Category: Array, Bit Manipulation, Prefix Sum
 *
 * Algorithm:
 * Precompute prefix XOR array so each range query [L, R] resolves in O(1) as prefix[R + 1] ^ prefix[L].
 *
 * Time Complexity: O(N + Q)
 * Space Complexity: O(N)
 */
public class LC1310_XORQueriesOfASubarray {
    public int[] xorQueries(int[] arr, int[][] queries) {
        int[] pref = new int[arr.length + 1];
        for (int i = 0; i < arr.length; i++) pref[i + 1] = pref[i] ^ arr[i];
        int[] res = new int[queries.length];
        for (int i = 0; i < queries.length; i++) res[i] = pref[queries[i][1] + 1] ^ pref[queries[i][0]];
        return res;
    }

    public static void main(String[] args) {
        LC1310_XORQueriesOfASubarray sol = new LC1310_XORQueriesOfASubarray();
        System.out.println(Arrays.toString(sol.xorQueries(new int[]{1,3,4,8}, new int[][]{{0,1},{1,2}}))); // [2, 7]
    }
}
"""),
        ("LC1318_MinFlipsAOrBEqualC.java", "LC1318 Minimum Flips to Make a OR b Equal to c", """/**
 * Problem: 1318. Minimum Flips to Make a OR b Equal to c
 * Difficulty: Medium
 * Category: Bit Manipulation
 *
 * Algorithm:
 * Inspect each of 31 bit positions: target 0 requires flipping both set bits; target 1 needs 1 flip if both 0.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC1318_MinFlipsAOrBEqualC {
    public int minFlips(int a, int b, int c) {
        int flips = 0;
        for (int i = 0; i < 31; i++) {
            int ba = (a >> i) & 1, bb = (b >> i) & 1, bc = (c >> i) & 1;
            if (bc == 0) flips += ba + bb;
            else if ((ba | bb) == 0) flips++;
        }
        return flips;
    }

    public static void main(String[] args) {
        LC1318_MinFlipsAOrBEqualC sol = new LC1318_MinFlipsAOrBEqualC();
        System.out.println(sol.minFlips(2, 6, 5)); // 3
    }
}
"""),
        ("LC1342_StepsToReduceToZero.java", "LC1342 Number of Steps to Reduce a Number to Zero", """/**
 * Problem: 1342. Number of Steps to Reduce a Number to Zero
 * Difficulty: Easy
 * Category: Math, Bit Manipulation
 *
 * Algorithm:
 * Count halving shifts plus bit subtractions iteratively until num reaches 0.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC1342_StepsToReduceToZero {
    public int numberOfSteps(int num) {
        int steps = 0;
        while (num > 0) {
            if ((num & 1) == 0) num >>= 1;
            else num--;
            steps++;
        }
        return steps;
    }

    public static void main(String[] args) {
        LC1342_StepsToReduceToZero sol = new LC1342_StepsToReduceToZero();
        System.out.println(sol.numberOfSteps(14)); // 6
    }
}
"""),
        ("LC1356_SortIntegersByNumberOf1Bits.java", "LC1356 Sort Integers by The Number of 1 Bits", """import java.util.*;

/**
 * Problem: 1356. Sort Integers by The Number of 1 Bits
 * Difficulty: Easy
 * Category: Array, Bit Manipulation, Sorting
 *
 * Algorithm:
 * Sort boxed copy by (Integer.bitCount(x), x) ascending and copy back to primitive array.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC1356_SortIntegersByNumberOf1Bits {
    public int[] sortByBits(int[] arr) {
        Integer[] box = new Integer[arr.length];
        for (int i = 0; i < arr.length; i++) box[i] = arr[i];
        Arrays.sort(box, (a, b) -> {
            int ca = Integer.bitCount(a), cb = Integer.bitCount(b);
            return ca != cb ? ca - cb : a - b;
        });
        for (int i = 0; i < arr.length; i++) arr[i] = box[i];
        return arr;
    }

    public static void main(String[] args) {
        LC1356_SortIntegersByNumberOf1Bits sol = new LC1356_SortIntegersByNumberOf1Bits();
        System.out.println(Arrays.toString(sol.sortByBits(new int[]{0,1,2,3,4,5,6,7,8})));
    }
}
"""),
        ("LC1371_LongestSubstringEvenVowels.java", "LC1371 Find the Longest Substring Containing Vowels in Even Counts", """import java.util.*;

/**
 * Problem: 1371. Find the Longest Substring Containing Vowels in Even Counts
 * Difficulty: Medium
 * Category: Hash Table, String, Bit Manipulation, Prefix Sum
 *
 * Algorithm:
 * Encode 5 vowel parities into a 5-bit prefix XOR mask and record earliest occurrence index for each mask [0..31].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1371_LongestSubstringEvenVowels {
    public int findTheLongestSubstring(String s) {
        int[] first = new int[32];
        Arrays.fill(first, -2);
        first[0] = -1;
        int mask = 0, best = 0;
        String vowels = "aeiou";
        for (int i = 0; i < s.length(); i++) {
            int v = vowels.indexOf(s.charAt(i));
            if (v >= 0) mask ^= (1 << v);
            if (first[mask] == -2) first[mask] = i;
            else best = Math.max(best, i - first[mask]);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1371_LongestSubstringEvenVowels sol = new LC1371_LongestSubstringEvenVowels();
        System.out.println(sol.findTheLongestSubstring("eleetminicoworoep")); // 13
    }
}
"""),
        ("LC1404_StepsReduceBinaryToOne.java", "LC1404 Number of Steps to Reduce a Number in Binary Representation to One", """/**
 * Problem: 1404. Number of Steps to Reduce a Number in Binary Representation to One
 * Difficulty: Medium
 * Category: String, Bit Manipulation
 *
 * Algorithm:
 * Scan binary digits right-to-left down to index 1 propagating carry; odd sum requires +2 steps (add 1 + shift), even takes 1 step.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1404_StepsReduceBinaryToOne {
    public int numSteps(String s) {
        int steps = 0, carry = 0;
        for (int i = s.length() - 1; i > 0; i--) {
            int bit = (s.charAt(i) - '0') + carry;
            if ((bit & 1) == 1) { carry = 1; steps += 2; }
            else steps++;
        }
        return steps + carry;
    }

    public static void main(String[] args) {
        LC1404_StepsReduceBinaryToOne sol = new LC1404_StepsReduceBinaryToOne();
        System.out.println(sol.numSteps("1101")); // 6
    }
}
""")
    ],
    7: [
        ("LC1442_CountTripletsEqualXOR.java", "LC1442 Count Triplets That Can Form Two Arrays of Equal XOR", """/**
 * Problem: 1442. Count Triplets That Can Form Two Arrays of Equal XOR
 * Difficulty: Medium
 * Category: Array, Hash Table, Math, Bit Manipulation, Prefix Sum
 *
 * Algorithm:
 * Two subarrays [i..j-1] and [j..k] share equal XOR iff XOR(i..k) == 0, contributing (k - i) valid splits per pair.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC1442_CountTripletsEqualXOR {
    public int countTriplets(int[] arr) {
        int n = arr.length, count = 0;
        int[] pref = new int[n + 1];
        for (int i = 0; i < n; i++) pref[i + 1] = pref[i] ^ arr[i];
        for (int i = 0; i < n; i++) {
            for (int k = i + 1; k < n; k++) {
                if (pref[i] == pref[k + 1]) count += k - i;
            }
        }
        return count;
    }

    public static void main(String[] args) {
        LC1442_CountTripletsEqualXOR sol = new LC1442_CountTripletsEqualXOR();
        System.out.println(sol.countTriplets(new int[]{2, 3, 1, 6, 7})); // 4
    }
}
"""),
        ("LC1486_XOROperationInAnArray.java", "LC1486 XOR Operation in an Array", """/**
 * Problem: 1486. XOR Operation in an Array
 * Difficulty: Easy
 * Category: Math, Bit Manipulation
 *
 * Algorithm:
 * Accumulate XOR directly across start + 2 * i for 0 <= i < n.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1486_XOROperationInAnArray {
    public int xorOperation(int n, int start) {
        int xor = 0;
        for (int i = 0; i < n; i++) xor ^= (start + 2 * i);
        return xor;
    }

    public static void main(String[] args) {
        LC1486_XOROperationInAnArray sol = new LC1486_XOROperationInAnArray();
        System.out.println(sol.xorOperation(5, 0)); // 8
    }
}
"""),
        ("LC1593_SplitStringMaxUniqueSubstrings.java", "LC1593 Split a String Into the Max Number of Unique Substrings", """import java.util.*;

/**
 * Problem: 1593. Split a String Into the Max Number of Unique Substrings
 * Difficulty: Medium
 * Category: Hash Table, String, Backtracking
 *
 * Algorithm:
 * DFS backtracking with branch-and-bound pruning when cur.size() + remainingChars <= best.
 *
 * Time Complexity: O(N * 2^N)
 * Space Complexity: O(N)
 */
public class LC1593_SplitStringMaxUniqueSubstrings {
    private int best = 0;

    public int maxUniqueSplit(String s) {
        best = 0;
        dfs(s, 0, new HashSet<>());
        return best;
    }

    private void dfs(String s, int idx, Set<String> seen) {
        if (seen.size() + (s.length() - idx) <= best) return;
        if (idx == s.length()) { best = Math.max(best, seen.size()); return; }
        for (int end = idx + 1; end <= s.length(); end++) {
            String sub = s.substring(idx, end);
            if (seen.add(sub)) {
                dfs(s, end, seen);
                seen.remove(sub);
            }
        }
    }

    public static void main(String[] args) {
        LC1593_SplitStringMaxUniqueSubstrings sol = new LC1593_SplitStringMaxUniqueSubstrings();
        System.out.println(sol.maxUniqueSplit("ababccc")); // 5
    }
}
"""),
        ("LC1680_ConcatConsecutiveBinaryNums.java", "LC1680 Concatenation of Consecutive Binary Numbers", """/**
 * Problem: 1680. Concatenation of Consecutive Binary Numbers
 * Difficulty: Medium
 * Category: Math, Bit Manipulation, Simulation
 *
 * Algorithm:
 * Increment bit-width whenever i is a power of two and shift accumulator left by bitWidth before ORing i.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1680_ConcatConsecutiveBinaryNums {
    public int concatenatedBinary(int n) {
        long mod = 1_000_000_007L, res = 0;
        int bits = 0;
        for (int i = 1; i <= n; i++) {
            if ((i & (i - 1)) == 0) bits++;
            res = ((res << bits) | i) % mod;
        }
        return (int) res;
    }

    public static void main(String[] args) {
        LC1680_ConcatConsecutiveBinaryNums sol = new LC1680_ConcatConsecutiveBinaryNums();
        System.out.println(sol.concatenatedBinary(3)); // 27
    }
}
"""),
        ("LC1720_DecodeXORedArray.java", "LC1720 Decode XORed Array", """import java.util.*;

/**
 * Problem: 1720. Decode XORed Array
 * Difficulty: Easy
 * Category: Array, Bit Manipulation
 *
 * Algorithm:
 * Invert XOR encoding sequentially using arr[i + 1] = arr[i] ^ encoded[i].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC1720_DecodeXORedArray {
    public int[] decode(int[] encoded, int first) {
        int[] res = new int[encoded.length + 1];
        res[0] = first;
        for (int i = 0; i < encoded.length; i++) res[i + 1] = res[i] ^ encoded[i];
        return res;
    }

    public static void main(String[] args) {
        LC1720_DecodeXORedArray sol = new LC1720_DecodeXORedArray();
        System.out.println(Arrays.toString(sol.decode(new int[]{1, 2, 3}, 1))); // [1,0,2,1]
    }
}
"""),
        ("LC1863_SumOfAllSubsetXORTotals.java", "LC1863 Sum of All Subset XOR Totals", """/**
 * Problem: 1863. Sum of All Subset XOR Totals
 * Difficulty: Easy
 * Category: Array, Math, Backtracking, Bit Manipulation, Combinatorics
 *
 * Algorithm:
 * Every bit set in at least one element appears in half of all 2^N subsets: sum equals (OR_all) << (N - 1).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1863_SumOfAllSubsetXORTotals {
    public int subsetXORSum(int[] nums) {
        int allOr = 0;
        for (int x : nums) allOr |= x;
        return allOr << (nums.length - 1);
    }

    public static void main(String[] args) {
        LC1863_SumOfAllSubsetXORTotals sol = new LC1863_SumOfAllSubsetXORTotals();
        System.out.println(sol.subsetXORSum(new int[]{5, 1, 6})); // 28
    }
}
""")
    ]
}

/**
 * Problem: 1220. Count Vowels Permutation
 * Difficulty: Hard
 * Category: Dynamic Programming
 *
 * Algorithm:
 * 5-state finite automaton counting transitions among {a, e, i, o, u} across length n.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1220_CountVowelsPermutation {
    public int countVowelPermutation(int n) {
        long mod = 1_000_000_007L;
        long a = 1, e = 1, i = 1, o = 1, u = 1;
        for (int step = 1; step < n; step++) {
            long na = (e + i + u) % mod;
            long ne = (a + i) % mod;
            long ni = (e + o) % mod;
            long no = i;
            long nu = (i + o) % mod;
            a = na; e = ne; i = ni; o = no; u = nu;
        }
        return (int) ((a + e + i + o + u) % mod);
    }

    public static void main(String[] args) {
        LC1220_CountVowelsPermutation sol = new LC1220_CountVowelsPermutation();
        System.out.println(sol.countVowelPermutation(2)); // 10
    }
}

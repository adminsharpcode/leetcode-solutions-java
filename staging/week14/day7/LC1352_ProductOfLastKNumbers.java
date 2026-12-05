import java.util.*;

/**
 * Problem: 1352. Product of the Last K Numbers
 * Difficulty: Medium
 * Category: Array, Math, Design, Data Stream, Prefix Sum
 *
 * Algorithm:
 * Maintain multiplicative prefix list resetting on zero so k-suffix queries run in O(1).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC1352_ProductOfLastKNumbers {
    private final List<Integer> pref = new ArrayList<>();

    public LC1352_ProductOfLastKNumbers() { pref.add(1); }

    public void add(int num) {
        if (num == 0) { pref.clear(); pref.add(1); }
        else pref.add(pref.get(pref.size() - 1) * num);
    }

    public int getProduct(int k) {
        int n = pref.size();
        return k >= n ? 0 : pref.get(n - 1) / pref.get(n - 1 - k);
    }

    public static void main(String[] args) {
        LC1352_ProductOfLastKNumbers p = new LC1352_ProductOfLastKNumbers();
        p.add(3); p.add(0); p.add(2); p.add(5); p.add(4);
        System.out.println(p.getProduct(2)); // 20
    }
}

/**
 * Problem: 990. Satisfiability of Equality Equations
 * Difficulty: Medium
 * Category: Array, String, Union Find, Graph
 *
 * Algorithm:
 * Union all equality pairs 'a==b' first across 26 alphabet nodes, then check every 'a!=b' has distinct roots.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0990_SatisfiabilityEqualityEquations {
    private final int[] parent = new int[26];

    public boolean equationsPossible(String[] equations) {
        for (int i = 0; i < 26; i++) parent[i] = i;
        for (String eq : equations) {
            if (eq.charAt(1) == '=') parent[find(eq.charAt(0) - 'a')] = find(eq.charAt(3) - 'a');
        }
        for (String eq : equations) {
            if (eq.charAt(1) == '!' && find(eq.charAt(0) - 'a') == find(eq.charAt(3) - 'a')) return false;
        }
        return true;
    }

    private int find(int x) { return parent[x] == x ? x : (parent[x] = find(parent[x])); }

    public static void main(String[] args) {
        LC0990_SatisfiabilityEqualityEquations sol = new LC0990_SatisfiabilityEqualityEquations();
        System.out.println(sol.equationsPossible(new String[]{"a==b","b!=a"})); // false
    }
}

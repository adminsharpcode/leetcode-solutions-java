import java.util.*;

/**
 * Problem: 721. Accounts Merge
 * Difficulty: Medium
 * Category: Array, Hash Table, String, Depth-First Search, Union Find
 *
 * Algorithm:
 * Union-Find connects account indices sharing any email, then groups and sorts emails per root account.
 *
 * Time Complexity: O(N * K log NK)
 * Space Complexity: O(N * K)
 */
public class LC0721_AccountsMerge {
    public List<List<String>> accountsMerge(List<List<String>> accounts) {
        int n = accounts.size();
        int[] parent = new int[n];
        for (int i = 0; i < n; i++) parent[i] = i;
        Map<String, Integer> emailToId = new HashMap<>();
        for (int i = 0; i < n; i++) {
            for (int j = 1; j < accounts.get(i).size(); j++) {
                String email = accounts.get(i).get(j);
                Integer owner = emailToId.putIfAbsent(email, i);
                if (owner != null) parent[find(parent, i)] = find(parent, owner);
            }
        }
        Map<Integer, TreeSet<String>> groups = new HashMap<>();
        for (Map.Entry<String, Integer> e : emailToId.entrySet()) {
            int root = find(parent, e.getValue());
            groups.computeIfAbsent(root, k -> new TreeSet<>()).add(e.getKey());
        }
        List<List<String>> res = new ArrayList<>();
        for (Map.Entry<Integer, TreeSet<String>> g : groups.entrySet()) {
            List<String> merged = new ArrayList<>();
            merged.add(accounts.get(g.getKey()).get(0));
            merged.addAll(g.getValue());
            res.add(merged);
        }
        return res;
    }

    private int find(int[] p, int x) { return p[x] == x ? x : (p[x] = find(p, p[x])); }

    public static void main(String[] args) {
        LC0721_AccountsMerge sol = new LC0721_AccountsMerge();
        System.out.println(sol.accountsMerge(Arrays.asList(Arrays.asList("John","a@b.com"), Arrays.asList("John","a@b.com","c@d.com"))));
    }
}

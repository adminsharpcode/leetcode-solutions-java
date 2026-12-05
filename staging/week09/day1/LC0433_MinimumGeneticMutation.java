import java.util.*;

/**
 * Problem: 433. Minimum Genetic Mutation
 * Difficulty: Medium
 * Category: Hash Table, String, Breadth-First Search
 *
 * Algorithm:
 * Shortest-path BFS mutating each of 8 gene positions over A/C/G/T against a HashSet bank.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0433_MinimumGeneticMutation {
    public int minMutation(String startGene, String endGene, String[] bank) {
        Set<String> valid = new HashSet<>(Arrays.asList(bank));
        if (!valid.contains(endGene)) return -1;
        Queue<String> q = new LinkedList<>();
        q.offer(startGene);
        char[] bases = {'A', 'C', 'G', 'T'};
        int steps = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                String cur = q.poll();
                if (cur.equals(endGene)) return steps;
                char[] arr = cur.toCharArray();
                for (int j = 0; j < 8; j++) {
                    char orig = arr[j];
                    for (char b : bases) {
                        arr[j] = b;
                        String next = new String(arr);
                        if (valid.remove(next)) q.offer(next);
                    }
                    arr[j] = orig;
                }
            }
            steps++;
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0433_MinimumGeneticMutation sol = new LC0433_MinimumGeneticMutation();
        System.out.println(sol.minMutation("AACCGGTT", "AACCGGTA", new String[]{"AACCGGTA"})); // 1
    }
}

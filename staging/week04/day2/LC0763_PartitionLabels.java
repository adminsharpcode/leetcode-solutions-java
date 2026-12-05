import java.util.*;

/**
 * Problem: 763. Partition Labels
 * Difficulty: Medium
 * Category: Hash Table, Two Pointers, String, Greedy
 *
 * Algorithm:
 * Precompute last index of every character.
 * Scan string expanding partition end = max(end, last[c]); emit partition whenever i == end.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0763_PartitionLabels {

    public List<Integer> partitionLabels(String s) {
        int[] last = new int[26];
        for (int i = 0; i < s.length(); i++) {
            last[s.charAt(i) - 'a'] = i;
        }
        List<Integer> res = new ArrayList<>();
        int start = 0, end = 0;
        for (int i = 0; i < s.length(); i++) {
            end = Math.max(end, last[s.charAt(i) - 'a']);
            if (i == end) {
                res.add(end - start + 1);
                start = end + 1;
            }
        }
        return res;
    }

    public static void main(String[] args) {
        LC0763_PartitionLabels sol = new LC0763_PartitionLabels();
        System.out.println(sol.partitionLabels("ababcbacadefegdehijhklij")); // [9, 7, 8]
    }
}

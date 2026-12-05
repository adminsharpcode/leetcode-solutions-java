import java.util.*;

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

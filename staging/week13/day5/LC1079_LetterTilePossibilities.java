/**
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

/**
 * Problem: 1395. Count Number of Teams
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Binary Indexed Tree
 *
 * Algorithm:
 * Pivot on middle soldier j counting smaller/larger elements strictly left and strictly right.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC1395_CountNumberOfTeams {
    public int numTeams(int[] rating) {
        int n = rating.length, teams = 0;
        for (int j = 1; j < n - 1; j++) {
            int leftSmaller = 0, leftLarger = 0, rightSmaller = 0, rightLarger = 0;
            for (int i = 0; i < j; i++) {
                if (rating[i] < rating[j]) leftSmaller++; else leftLarger++;
            }
            for (int k = j + 1; k < n; k++) {
                if (rating[k] < rating[j]) rightSmaller++; else rightLarger++;
            }
            teams += leftSmaller * rightLarger + leftLarger * rightSmaller;
        }
        return teams;
    }

    public static void main(String[] args) {
        LC1395_CountNumberOfTeams sol = new LC1395_CountNumberOfTeams();
        System.out.println(sol.numTeams(new int[]{2, 5, 3, 4, 1})); // 3
    }
}

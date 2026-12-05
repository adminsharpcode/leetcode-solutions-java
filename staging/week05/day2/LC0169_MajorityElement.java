/**
 * Problem: 169. Majority Element
 * Difficulty: Easy
 * Category: Array, Hash Table, Counting, Sorting
 *
 * Algorithm:
 * Boyer-Moore Majority Vote maintaining candidate and net vote balance in O(1) space.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0169_MajorityElement {
    public int majorityElement(int[] nums) {
        int cand = 0, votes = 0;
        for (int x : nums) {
            if (votes == 0) cand = x;
            votes += (x == cand) ? 1 : -1;
        }
        return cand;
    }

    public static void main(String[] args) {
        LC0169_MajorityElement sol = new LC0169_MajorityElement();
        System.out.println(sol.majorityElement(new int[]{2, 2, 1, 1, 1, 2, 2})); // 2
    }
}

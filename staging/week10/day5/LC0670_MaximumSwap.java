/**
 * Problem: 670. Maximum Swap
 * Difficulty: Medium
 * Category: Math, Greedy
 *
 * Algorithm:
 * Record last position of digits 0..9; swap leftmost digit with highest strictly larger rightmost digit.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0670_MaximumSwap {
    public int maximumSwap(int num) {
        char[] d = String.valueOf(num).toCharArray();
        int[] last = new int[10];
        for (int i = 0; i < d.length; i++) last[d[i] - '0'] = i;
        for (int i = 0; i < d.length; i++) {
            for (int dig = 9; dig > d[i] - '0'; dig--) {
                if (last[dig] > i) {
                    char tmp = d[i]; d[i] = d[last[dig]]; d[last[dig]] = tmp;
                    return Integer.parseInt(new String(d));
                }
            }
        }
        return num;
    }

    public static void main(String[] args) {
        LC0670_MaximumSwap sol = new LC0670_MaximumSwap();
        System.out.println(sol.maximumSwap(2736)); // 7236
    }
}

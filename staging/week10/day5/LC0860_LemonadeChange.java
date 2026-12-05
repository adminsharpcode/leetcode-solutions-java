/**
 * Problem: 860. Lemonade Change
 * Difficulty: Easy
 * Category: Array, Greedy
 *
 * Algorithm:
 * Maintain counts of $5 and $10 bills; prefer giving $10+$5 change before breaking three $5 bills for $20.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0860_LemonadeChange {
    public boolean lemonadeChange(int[] bills) {
        int five = 0, ten = 0;
        for (int b : bills) {
            if (b == 5) five++;
            else if (b == 10) { if (five == 0) return false; five--; ten++; }
            else {
                if (ten > 0 && five > 0) { ten--; five--; }
                else if (five >= 3) five -= 3;
                else return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0860_LemonadeChange sol = new LC0860_LemonadeChange();
        System.out.println(sol.lemonadeChange(new int[]{5,5,5,10,20})); // true
    }
}

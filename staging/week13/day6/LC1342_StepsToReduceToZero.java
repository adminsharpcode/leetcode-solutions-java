/**
 * Problem: 1342. Number of Steps to Reduce a Number to Zero
 * Difficulty: Easy
 * Category: Math, Bit Manipulation
 *
 * Algorithm:
 * Count halving shifts plus bit subtractions iteratively until num reaches 0.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC1342_StepsToReduceToZero {
    public int numberOfSteps(int num) {
        int steps = 0;
        while (num > 0) {
            if ((num & 1) == 0) num >>= 1;
            else num--;
            steps++;
        }
        return steps;
    }

    public static void main(String[] args) {
        LC1342_StepsToReduceToZero sol = new LC1342_StepsToReduceToZero();
        System.out.println(sol.numberOfSteps(14)); // 6
    }
}

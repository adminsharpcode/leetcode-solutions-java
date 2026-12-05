import java.util.*;

/**
 * Problem: 682. Baseball Game
 * Difficulty: Easy
 * Category: Array, Stack, Simulation
 *
 * Algorithm:
 * Simulate score stack handling '+', 'D', 'C', and integer rounds sequentially.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0682_BaseballGame {
    public int calPoints(String[] operations) {
        List<Integer> st = new ArrayList<>();
        for (String op : operations) {
            int sz = st.size();
            if (op.equals("+")) st.add(st.get(sz - 1) + st.get(sz - 2));
            else if (op.equals("D")) st.add(st.get(sz - 1) * 2);
            else if (op.equals("C")) st.remove(sz - 1);
            else st.add(Integer.parseInt(op));
        }
        int sum = 0;
        for (int s : st) sum += s;
        return sum;
    }

    public static void main(String[] args) {
        LC0682_BaseballGame sol = new LC0682_BaseballGame();
        System.out.println(sol.calPoints(new String[]{"5","2","C","D","+"})); // 30
    }
}

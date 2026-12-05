import java.util.*;

/**
 * Problem: 735. Asteroid Collision
 * Difficulty: Medium
 * Category: Array, Stack, Simulation
 *
 * Algorithm:
 * Stack resolves left-moving negative asteroids colliding against positive top elements.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0735_AsteroidCollision {
    public int[] asteroidCollision(int[] asteroids) {
        Deque<Integer> st = new ArrayDeque<>();
        for (int ast : asteroids) {
            boolean alive = true;
            while (alive && ast < 0 && !st.isEmpty() && st.peekLast() > 0) {
                int top = st.peekLast();
                if (top < -ast) st.pollLast();
                else if (top == -ast) { st.pollLast(); alive = false; }
                else alive = false;
            }
            if (alive) st.offerLast(ast);
        }
        int[] out = new int[st.size()];
        int i = 0;
        for (int v : st) out[i++] = v;
        return out;
    }

    public static void main(String[] args) {
        LC0735_AsteroidCollision sol = new LC0735_AsteroidCollision();
        System.out.println(Arrays.toString(sol.asteroidCollision(new int[]{5, 10, -5}))); // [5, 10]
    }
}

/**
 * Problem: 319. Bulb Switcher
 * Difficulty: Medium
 * Category: Math, Brainteaser
 *
 * Algorithm:
 * Only perfect squares have an odd number of divisors and remain toggled ON; answer equals floor(sqrt(n)).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0319_BulbSwitcher {
    public int bulbSwitch(int n) {
        return (int) Math.sqrt(n);
    }

    public static void main(String[] args) {
        LC0319_BulbSwitcher sol = new LC0319_BulbSwitcher();
        System.out.println(sol.bulbSwitch(3)); // 1
        System.out.println(sol.bulbSwitch(9)); // 3
    }
}

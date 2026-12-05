/**
 * Problem: 605. Can Place Flowers
 * Difficulty: Easy
 * Category: Array, Greedy
 *
 * Algorithm:
 * Greedily plant at every empty slot whose left and right neighbors are also empty (or boundaries).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0605_CanPlaceFlowers {
    public boolean canPlaceFlowers(int[] flowerbed, int n) {
        for (int i = 0; i < flowerbed.length && n > 0; i++) {
            if (flowerbed[i] == 0) {
                boolean leftEmpty = (i == 0 || flowerbed[i - 1] == 0);
                boolean rightEmpty = (i == flowerbed.length - 1 || flowerbed[i + 1] == 0);
                if (leftEmpty && rightEmpty) {
                    flowerbed[i] = 1;
                    n--;
                }
            }
        }
        return n <= 0;
    }

    public static void main(String[] args) {
        LC0605_CanPlaceFlowers sol = new LC0605_CanPlaceFlowers();
        System.out.println(sol.canPlaceFlowers(new int[]{1,0,0,0,1}, 1)); // true
    }
}

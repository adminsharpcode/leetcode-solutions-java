/**
 * Problem: 1603. Design Parking System
 * Difficulty: Easy
 * Category: Design, Simulation, Counting
 *
 * Algorithm:
 * Direct fixed 4-element slot counter array decrementing per valid carType arrival.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC1603_DesignParkingSystem {
    private final int[] slots;

    public LC1603_DesignParkingSystem(int big, int medium, int small) {
        slots = new int[]{0, big, medium, small};
    }

    public boolean addCar(int carType) {
        if (slots[carType] == 0) return false;
        slots[carType]--;
        return true;
    }

    public static void main(String[] args) {
        LC1603_DesignParkingSystem ps = new LC1603_DesignParkingSystem(1, 1, 0);
        System.out.println(ps.addCar(1) + "," + ps.addCar(3)); // true,false
    }
}

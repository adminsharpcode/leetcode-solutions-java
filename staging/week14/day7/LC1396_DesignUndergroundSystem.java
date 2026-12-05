import java.util.*;

/**
 * Problem: 1396. Design Underground System
 * Difficulty: Medium
 * Category: Hash Table, String, Design
 *
 * Algorithm:
 * Track active trips (id -> [station, t]) and accumulate route totals (src->dst -> [sumTime, tripCount]).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(P + R)
 */
public class LC1396_DesignUndergroundSystem {
    private static class Trip { String st; int t; Trip(String s, int tm){st=s;t=tm;} }
    private final Map<Integer, Trip> active = new HashMap<>();
    private final Map<String, long[]> stats = new HashMap<>();

    public void checkIn(int id, String stationName, int t) { active.put(id, new Trip(stationName, t)); }

    public void checkOut(int id, String stationName, int t) {
        Trip tr = active.remove(id);
        long[] st = stats.computeIfAbsent(tr.st + "->" + stationName, k -> new long[2]);
        st[0] += (t - tr.t); st[1]++;
    }

    public double getAverageTime(String startStation, String endStation) {
        long[] st = stats.get(startStation + "->" + endStation);
        return (double) st[0] / st[1];
    }

    public static void main(String[] args) {
        LC1396_DesignUndergroundSystem us = new LC1396_DesignUndergroundSystem();
        us.checkIn(45, "Leyton", 3);
        us.checkOut(45, "Waterloo", 15);
        System.out.println(us.getAverageTime("Leyton", "Waterloo")); // 12.0
    }
}

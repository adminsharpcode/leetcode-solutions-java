WEEK_NUM = 10
WEEK_THEME = "Binary Search, Sorting & Greedy"

DAYS = {
    1: [
        ("LC0154_FindMinRotatedSortedArrayII.java", "LC0154 Find Minimum in Rotated Sorted Array II", """/**
 * Problem: 154. Find Minimum in Rotated Sorted Array II
 * Difficulty: Hard
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Modified binary search comparing mid against right; shrink right by 1 when nums[mid] == nums[right].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0154_FindMinRotatedSortedArrayII {
    public int findMin(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] < nums[hi]) hi = mid;
            else if (nums[mid] > nums[hi]) lo = mid + 1;
            else hi--;
        }
        return nums[lo];
    }

    public static void main(String[] args) {
        LC0154_FindMinRotatedSortedArrayII sol = new LC0154_FindMinRotatedSortedArrayII();
        System.out.println(sol.findMin(new int[]{2, 2, 2, 0, 1})); // 0
    }
}
"""),
        ("LC0275_HIndexII.java", "LC0275 H-Index II", """/**
 * Problem: 275. H-Index II
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search sorted ascending citations locating leftmost index i where citations[i] >= n - i.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0275_HIndexII {
    public int hIndex(int[] citations) {
        int n = citations.length, lo = 0, hi = n - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (citations[mid] >= n - mid) hi = mid - 1;
            else lo = mid + 1;
        }
        return n - lo;
    }

    public static void main(String[] args) {
        LC0275_HIndexII sol = new LC0275_HIndexII();
        System.out.println(sol.hIndex(new int[]{0, 1, 3, 5, 6})); // 3
    }
}
"""),
        ("LC0367_ValidPerfectSquare.java", "LC0367 Valid Perfect Square", """/**
 * Problem: 367. Valid Perfect Square
 * Difficulty: Easy
 * Category: Math, Binary Search
 *
 * Algorithm:
 * Binary search in [1, num/2 + 1] using long arithmetic to prevent square overflow.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0367_ValidPerfectSquare {
    public boolean isPerfectSquare(int num) {
        long lo = 1, hi = num;
        while (lo <= hi) {
            long mid = lo + (hi - lo) / 2;
            long sq = mid * mid;
            if (sq == num) return true;
            if (sq < num) lo = mid + 1;
            else hi = mid - 1;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0367_ValidPerfectSquare sol = new LC0367_ValidPerfectSquare();
        System.out.println(sol.isPerfectSquare(16)); // true
        System.out.println(sol.isPerfectSquare(14)); // false
    }
}
"""),
        ("LC0374_GuessNumberHigherOrLower.java", "LC0374 Guess Number Higher or Lower", """/**
 * Problem: 374. Guess Number Higher or Lower
 * Difficulty: Easy
 * Category: Binary Search, Interactive
 *
 * Algorithm:
 * Standard closed-interval binary search narrowing pick range using guess(mid) comparator.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0374_GuessNumberHigherOrLower {
    private int target = 6;
    private int guess(int num) { return Integer.compare(target, num); }

    public int guessNumber(int n) {
        int lo = 1, hi = n;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            int g = guess(mid);
            if (g == 0) return mid;
            if (g < 0) hi = mid - 1;
            else lo = mid + 1;
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0374_GuessNumberHigherOrLower sol = new LC0374_GuessNumberHigherOrLower();
        System.out.println(sol.guessNumber(10)); // 6
    }
}
"""),
        ("LC0410_SplitArrayLargestSum.java", "LC0410 Split Array Largest Sum", """/**
 * Problem: 410. Split Array Largest Sum
 * Difficulty: Hard
 * Category: Array, Binary Search, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Binary search feasible maximum subarray sum threshold in [maxElem, totalSum] checked greedily in O(N).
 *
 * Time Complexity: O(N log S)
 * Space Complexity: O(1)
 */
public class LC0410_SplitArrayLargestSum {
    public int splitArray(int[] nums, int k) {
        int lo = 0, hi = 0;
        for (int n : nums) { lo = Math.max(lo, n); hi += n; }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (canSplit(nums, k, mid)) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    private boolean canSplit(int[] nums, int k, int cap) {
        int parts = 1, sum = 0;
        for (int n : nums) {
            if (sum + n > cap) { parts++; sum = n; }
            else sum += n;
        }
        return parts <= k;
    }

    public static void main(String[] args) {
        LC0410_SplitArrayLargestSum sol = new LC0410_SplitArrayLargestSum();
        System.out.println(sol.splitArray(new int[]{7,2,5,10,8}, 2)); // 18
    }
}
"""),
        ("LC0441_ArrangingCoins.java", "LC0441 Arranging Coins", """/**
 * Problem: 441. Arranging Coins
 * Difficulty: Easy
 * Category: Math, Binary Search
 *
 * Algorithm:
 * Binary search largest k such that k * (k + 1) / 2 <= n using long to prevent overflow.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0441_ArrangingCoins {
    public int arrangeCoins(int n) {
        long lo = 0, hi = n;
        while (lo <= hi) {
            long mid = lo + (hi - lo) / 2;
            long coins = mid * (mid + 1) / 2;
            if (coins == n) return (int) mid;
            if (coins < n) lo = mid + 1;
            else hi = mid - 1;
        }
        return (int) hi;
    }

    public static void main(String[] args) {
        LC0441_ArrangingCoins sol = new LC0441_ArrangingCoins();
        System.out.println(sol.arrangeCoins(8)); // 3
    }
}
""")
    ],
    2: [
        ("LC0455_AssignCookies.java", "LC0455 Assign Cookies", """import java.util.*;

/**
 * Problem: 455. Assign Cookies
 * Difficulty: Easy
 * Category: Array, Two Pointers, Greedy, Sorting
 *
 * Algorithm:
 * Sort greed factors and cookie sizes ascending; match smallest adequate cookie per child greedily.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0455_AssignCookies {
    public int findContentChildren(int[] g, int[] s) {
        Arrays.sort(g);
        Arrays.sort(s);
        int child = 0, cookie = 0;
        while (child < g.length && cookie < s.length) {
            if (s[cookie] >= g[child]) child++;
            cookie++;
        }
        return child;
    }

    public static void main(String[] args) {
        LC0455_AssignCookies sol = new LC0455_AssignCookies();
        System.out.println(sol.findContentChildren(new int[]{1,2,3}, new int[]{1,1})); // 1
    }
}
"""),
        ("LC0475_Heaters.java", "LC0475 Heaters", """import java.util.*;

/**
 * Problem: 475. Heaters
 * Difficulty: Medium
 * Category: Array, Two Pointers, Binary Search, Sorting
 *
 * Algorithm:
 * Sort houses and heaters; advance heater index until next heater is strictly closer, tracking global max radius.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0475_Heaters {
    public int findRadius(int[] houses, int[] heaters) {
        Arrays.sort(houses);
        Arrays.sort(heaters);
        int i = 0, radius = 0;
        for (int h : houses) {
            while (i + 1 < heaters.length && Math.abs(heaters[i + 1] - h) <= Math.abs(heaters[i] - h)) i++;
            radius = Math.max(radius, Math.abs(heaters[i] - h));
        }
        return radius;
    }

    public static void main(String[] args) {
        LC0475_Heaters sol = new LC0475_Heaters();
        System.out.println(sol.findRadius(new int[]{1,2,3,4}, new int[]{1,4})); // 1
    }
}
"""),
        ("LC0528_RandomPickWithWeight.java", "LC0528 Random Pick with Weight", """import java.util.*;

/**
 * Problem: 528. Random Pick with Weight
 * Difficulty: Medium
 * Category: Array, Math, Binary Search, Prefix Sum, Randomized
 *
 * Algorithm:
 * Precompute prefix weights and binary search a uniform target in [1, totalWeight].
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(N)
 */
public class LC0528_RandomPickWithWeight {
    private final int[] prefix;
    private final Random rand = new Random();

    public LC0528_RandomPickWithWeight(int[] w) {
        prefix = new int[w.length];
        prefix[0] = w[0];
        for (int i = 1; i < w.length; i++) prefix[i] = prefix[i - 1] + w[i];
    }

    public int pickIndex() {
        int target = rand.nextInt(prefix[prefix.length - 1]) + 1;
        int lo = 0, hi = prefix.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (prefix[mid] < target) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC0528_RandomPickWithWeight picker = new LC0528_RandomPickWithWeight(new int[]{1, 3});
        System.out.println(picker.pickIndex());
    }
}
"""),
        ("LC0540_SingleElementSortedArray.java", "LC0540 Single Element in a Sorted Array", """/**
 * Problem: 540. Single Element in a Sorted Array
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Force mid even; intact pairs satisfy nums[mid] == nums[mid + 1], narrowing search strictly past pair.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0540_SingleElementSortedArray {
    public int singleNonDuplicate(int[] nums) {
        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if ((mid & 1) == 1) mid--;
            if (nums[mid] == nums[mid + 1]) lo = mid + 2;
            else hi = mid;
        }
        return nums[lo];
    }

    public static void main(String[] args) {
        LC0540_SingleElementSortedArray sol = new LC0540_SingleElementSortedArray();
        System.out.println(sol.singleNonDuplicate(new int[]{1,1,2,3,3,4,4,8,8})); // 2
    }
}
"""),
        ("LC0658_FindKClosestElements.java", "LC0658 Find K Closest Elements", """import java.util.*;

/**
 * Problem: 658. Find K Closest Elements
 * Difficulty: Medium
 * Category: Array, Two Pointers, Binary Search, Sliding Window
 *
 * Algorithm:
 * Binary search left window start in [0, n - k] comparing distance x - arr[mid] vs arr[mid + k] - x.
 *
 * Time Complexity: O(log N + K)
 * Space Complexity: O(1)
 */
public class LC0658_FindKClosestElements {
    public List<Integer> findClosestElements(int[] arr, int k, int x) {
        int lo = 0, hi = arr.length - k;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (x - arr[mid] > arr[mid + k] - x) lo = mid + 1;
            else hi = mid;
        }
        List<Integer> res = new ArrayList<>();
        for (int i = lo; i < lo + k; i++) res.add(arr[i]);
        return res;
    }

    public static void main(String[] args) {
        LC0658_FindKClosestElements sol = new LC0658_FindKClosestElements();
        System.out.println(sol.findClosestElements(new int[]{1,2,3,4,5}, 4, 3)); // [1,2,3,4]
    }
}
"""),
        ("LC0744_SmallestLetterGreaterThanTarget.java", "LC0744 Find Smallest Letter Greater Than Target", """/**
 * Problem: 744. Find Smallest Letter Greater Than Target
 * Difficulty: Easy
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Lower-bound binary search wrapping around to index 0 when target >= last letter.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0744_SmallestLetterGreaterThanTarget {
    public char nextGreatestLetter(char[] letters, char target) {
        int lo = 0, hi = letters.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (letters[mid] <= target) lo = mid + 1;
            else hi = mid - 1;
        }
        return letters[lo % letters.length];
    }

    public static void main(String[] args) {
        LC0744_SmallestLetterGreaterThanTarget sol = new LC0744_SmallestLetterGreaterThanTarget();
        System.out.println(sol.nextGreatestLetter(new char[]{'c','f','j'}, 'a')); // c
    }
}
""")
    ],
    3: [
        ("LC0852_PeakIndexMountainArray.java", "LC0852 Peak Index in a Mountain Array", """/**
 * Problem: 852. Peak Index in a Mountain Array
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Compare mid slope arr[mid] vs arr[mid + 1] to locate strict mountain peak in O(log N).
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0852_PeakIndexMountainArray {
    public int peakIndexInMountainArray(int[] arr) {
        int lo = 0, hi = arr.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (arr[mid] < arr[mid + 1]) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC0852_PeakIndexMountainArray sol = new LC0852_PeakIndexMountainArray();
        System.out.println(sol.peakIndexInMountainArray(new int[]{0, 2, 1, 0})); // 1
    }
}
"""),
        ("LC0981_TimeBasedKeyValueStore.java", "LC0981 Time Based Key-Value Store", """import java.util.*;

/**
 * Problem: 981. Time Based Key-Value Store
 * Difficulty: Medium
 * Category: Hash Table, String, Binary Search, Design
 *
 * Algorithm:
 * Per-key sorted timestamp array with binary search returning floor value <= timestamp.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(N)
 */
public class LC0981_TimeBasedKeyValueStore {
    private static class Entry { int t; String v; Entry(int ts, String val){t=ts;v=val;} }
    private final Map<String, List<Entry>> map = new HashMap<>();

    public void set(String key, String value, int timestamp) {
        map.computeIfAbsent(key, k -> new ArrayList<>()).add(new Entry(timestamp, value));
    }

    public String get(String key, int timestamp) {
        List<Entry> list = map.get(key);
        if (list == null) return "";
        int lo = 0, hi = list.size() - 1;
        String res = "";
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (list.get(mid).t <= timestamp) { res = list.get(mid).v; lo = mid + 1; }
            else hi = mid - 1;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0981_TimeBasedKeyValueStore tm = new LC0981_TimeBasedKeyValueStore();
        tm.set("foo", "bar", 1);
        System.out.println(tm.get("foo", 3)); // bar
    }
}
"""),
        ("LC1011_CapacityToShipPackages.java", "LC1011 Capacity To Ship Packages Within D Days", """/**
 * Problem: 1011. Capacity To Ship Packages Within D Days
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search minimum vessel capacity between max(weights) and sum(weights) verified greedily.
 *
 * Time Complexity: O(N log S)
 * Space Complexity: O(1)
 */
public class LC1011_CapacityToShipPackages {
    public int shipWithinDays(int[] weights, int days) {
        int lo = 0, hi = 0;
        for (int w : weights) { lo = Math.max(lo, w); hi += w; }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int needed = 1, load = 0;
            for (int w : weights) {
                if (load + w > mid) { needed++; load = w; }
                else load += w;
            }
            if (needed <= days) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC1011_CapacityToShipPackages sol = new LC1011_CapacityToShipPackages();
        System.out.println(sol.shipWithinDays(new int[]{1,2,3,4,5,6,7,8,9,10}, 5)); // 15
    }
}
"""),
        ("LC1283_FindSmallestDivisor.java", "LC1283 Find the Smallest Divisor Given a Threshold", """/**
 * Problem: 1283. Find the Smallest Divisor Given a Threshold
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search smallest integer divisor d in [1, max] where sum(ceil(nums[i] / d)) <= threshold.
 *
 * Time Complexity: O(N log M)
 * Space Complexity: O(1)
 */
public class LC1283_FindSmallestDivisor {
    public int smallestDivisor(int[] nums, int threshold) {
        int lo = 1, hi = 0;
        for (int n : nums) hi = Math.max(hi, n);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int sum = 0;
            for (int n : nums) sum += (n + mid - 1) / mid;
            if (sum <= threshold) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC1283_FindSmallestDivisor sol = new LC1283_FindSmallestDivisor();
        System.out.println(sol.smallestDivisor(new int[]{1,2,5,9}, 6)); // 5
    }
}
"""),
        ("LC1482_MinDaysMakeMBouquets.java", "LC1482 Minimum Number of Days to Make m Bouquets", """/**
 * Problem: 1482. Minimum Number of Days to Make m Bouquets
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search minimum bloom day checking whether m adjacent runs of size k are ready.
 *
 * Time Complexity: O(N log D)
 * Space Complexity: O(1)
 */
public class LC1482_MinDaysMakeMBouquets {
    public int minDays(int[] bloomDay, int m, int k) {
        if ((long) m * k > bloomDay.length) return -1;
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int d : bloomDay) { lo = Math.min(lo, d); hi = Math.max(hi, d); }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int bouquets = 0, streak = 0;
            for (int d : bloomDay) {
                if (d <= mid) {
                    if (++streak == k) { bouquets++; streak = 0; }
                } else streak = 0;
            }
            if (bouquets >= m) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC1482_MinDaysMakeMBouquets sol = new LC1482_MinDaysMakeMBouquets();
        System.out.println(sol.minDays(new int[]{1,10,3,10,2}, 3, 1)); // 3
    }
}
"""),
        ("LC1552_MagneticForceBetweenTwoBalls.java", "LC1552 Magnetic Force Between Two Balls", """import java.util.*;

/**
 * Problem: 1552. Magnetic Force Between Two Balls
 * Difficulty: Medium
 * Category: Array, Binary Search, Sorting
 *
 * Algorithm:
 * Sort basket positions; binary search largest minimum pairwise separation supporting m placed balls greedily.
 *
 * Time Complexity: O(N log P)
 * Space Complexity: O(1)
 */
public class LC1552_MagneticForceBetweenTwoBalls {
    public int maxDistance(int[] position, int m) {
        Arrays.sort(position);
        int lo = 1, hi = position[position.length - 1] - position[0], ans = 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (canPlace(position, m, mid)) { ans = mid; lo = mid + 1; }
            else hi = mid - 1;
        }
        return ans;
    }

    private boolean canPlace(int[] pos, int m, int dist) {
        int cnt = 1, last = pos[0];
        for (int i = 1; i < pos.length && cnt < m; i++) {
            if (pos[i] - last >= dist) { cnt++; last = pos[i]; }
        }
        return cnt >= m;
    }

    public static void main(String[] args) {
        LC1552_MagneticForceBetweenTwoBalls sol = new LC1552_MagneticForceBetweenTwoBalls();
        System.out.println(sol.maxDistance(new int[]{1,2,3,4,7}, 3)); // 3
    }
}
""")
    ],
    4: [
        ("LC1870_MinSpeedArriveOnTime.java", "LC1870 Minimum Speed to Arrive on Time", """/**
 * Problem: 1870. Minimum Speed to Arrive on Time
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search integer speed in [1, 10^7], rounding up intermediate segment times and keeping exact final float.
 *
 * Time Complexity: O(N log M)
 * Space Complexity: O(1)
 */
public class LC1870_MinSpeedArriveOnTime {
    public int minSpeedOnTime(int[] dist, double hour) {
        if (hour <= dist.length - 1) return -1;
        int lo = 1, hi = 10_000_000, ans = -1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            double total = 0;
            for (int i = 0; i < dist.length - 1; i++) total += (dist[i] + mid - 1) / mid;
            total += (double) dist[dist.length - 1] / mid;
            if (total <= hour) { ans = mid; hi = mid - 1; }
            else lo = mid + 1;
        }
        return ans;
    }

    public static void main(String[] args) {
        LC1870_MinSpeedArriveOnTime sol = new LC1870_MinSpeedArriveOnTime();
        System.out.println(sol.minSpeedOnTime(new int[]{1,3,2}, 2.7)); // 3
    }
}
"""),
        ("LC2064_MinimizedMaxProductsDistributed.java", "LC2064 Minimized Maximum of Products Distributed to Any Store", """/**
 * Problem: 2064. Minimized Maximum of Products Distributed to Any Store
 * Difficulty: Medium
 * Category: Array, Binary Search
 *
 * Algorithm:
 * Binary search upper bound x per store checking sum(ceil(q / x)) <= n stores.
 *
 * Time Complexity: O(M log Q)
 * Space Complexity: O(1)
 */
public class LC2064_MinimizedMaxProductsDistributed {
    public int minimizedMaximum(int n, int[] quantities) {
        int lo = 1, hi = 0;
        for (int q : quantities) hi = Math.max(hi, q);
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int stores = 0;
            for (int q : quantities) stores += (q + mid - 1) / mid;
            if (stores <= n) hi = mid;
            else lo = mid + 1;
        }
        return lo;
    }

    public static void main(String[] args) {
        LC2064_MinimizedMaxProductsDistributed sol = new LC2064_MinimizedMaxProductsDistributed();
        System.out.println(sol.minimizedMaximum(6, new int[]{11, 6})); // 3
    }
}
"""),
        ("LC2300_SuccessfulPairsSpellsPotions.java", "LC2300 Successful Pairs of Spells and Potions", """import java.util.*;

/**
 * Problem: 2300. Successful Pairs of Spells and Potions
 * Difficulty: Medium
 * Category: Array, Two Pointers, Binary Search, Sorting
 *
 * Algorithm:
 * Sort potions ascending; for each spell compute ceil(success / spell) threshold and binary search first valid index.
 *
 * Time Complexity: O(N log M)
 * Space Complexity: O(1)
 */
public class LC2300_SuccessfulPairsSpellsPotions {
    public int[] successfulPairs(int[] spells, int[] potions, long success) {
        Arrays.sort(potions);
        int m = potions.length;
        int[] res = new int[spells.length];
        for (int i = 0; i < spells.length; i++) {
            long minPot = (success + spells[i] - 1) / spells[i];
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = lo + (hi - lo) / 2;
                if (potions[mid] >= minPot) hi = mid;
                else lo = mid + 1;
            }
            res[i] = m - lo;
        }
        return res;
    }

    public static void main(String[] args) {
        LC2300_SuccessfulPairsSpellsPotions sol = new LC2300_SuccessfulPairsSpellsPotions();
        System.out.println(Arrays.toString(sol.successfulPairs(new int[]{5,1,3}, new int[]{1,2,3,4,5}, 7))); // [4,0,3]
    }
}
"""),
        ("LC0164_MaximumGap.java", "LC0164 Maximum Gap", """import java.util.*;

/**
 * Problem: 164. Maximum Gap
 * Difficulty: Medium
 * Category: Array, Sorting, Bucket Sort, Radix Sort
 *
 * Algorithm:
 * Pigeonhole bucket sort distributes elements into buckets of width max(1, (max - min) / (n - 1)); compare adjacent bucket extremes.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0164_MaximumGap {
    public int maximumGap(int[] nums) {
        int n = nums.length;
        if (n < 2) return 0;
        int min = Integer.MAX_VALUE, max = Integer.MIN_VALUE;
        for (int x : nums) { min = Math.min(min, x); max = Math.max(max, x); }
        if (min == max) return 0;

        int gap = Math.max(1, (max - min) / (n - 1));
        int count = (max - min) / gap + 1;
        int[] bMin = new int[count], bMax = new int[count];
        Arrays.fill(bMin, Integer.MAX_VALUE);
        Arrays.fill(bMax, Integer.MIN_VALUE);

        for (int x : nums) {
            int b = (x - min) / gap;
            bMin[b] = Math.min(bMin[b], x);
            bMax[b] = Math.max(bMax[b], x);
        }
        int best = 0, prevMax = min;
        for (int i = 0; i < count; i++) {
            if (bMin[i] == Integer.MAX_VALUE) continue;
            best = Math.max(best, bMin[i] - prevMax);
            prevMax = bMax[i];
        }
        return best;
    }

    public static void main(String[] args) {
        LC0164_MaximumGap sol = new LC0164_MaximumGap();
        System.out.println(sol.maximumGap(new int[]{3, 6, 9, 1})); // 3
    }
}
"""),
        ("LC0324_WiggleSortII.java", "LC0324 Wiggle Sort II", """import java.util.*;

/**
 * Problem: 324. Wiggle Sort II
 * Difficulty: Medium
 * Category: Array, Divide and Conquer, Sorting
 *
 * Algorithm:
 * Sort copy descending and weave larger half into odd slots and smaller half into even slots from top down.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0324_WiggleSortII {
    public void wiggleSort(int[] nums) {
        int[] sorted = nums.clone();
        Arrays.sort(sorted);
        int n = nums.length, mid = (n - 1) / 2, end = n - 1;
        for (int i = 0; i < n; i++) {
            nums[i] = (i % 2 == 0) ? sorted[mid--] : sorted[end--];
        }
    }

    public static void main(String[] args) {
        LC0324_WiggleSortII sol = new LC0324_WiggleSortII();
        int[] a = {1, 5, 1, 1, 6, 4};
        sol.wiggleSort(a);
        System.out.println(Arrays.toString(a));
    }
}
"""),
        ("LC0406_QueueReconstructionByHeight.java", "LC0406 Queue Reconstruction by Height", """import java.util.*;

/**
 * Problem: 406. Queue Reconstruction by Height
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort descending by height (tiebreak ascending k) and insert greedily at index k.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0406_QueueReconstructionByHeight {
    public int[][] reconstructQueue(int[][] people) {
        Arrays.sort(people, (a, b) -> a[0] != b[0] ? b[0] - a[0] : a[1] - b[1]);
        List<int[]> res = new ArrayList<>();
        for (int[] p : people) res.add(p[1], p);
        return res.toArray(new int[people.length][]);
    }

    public static void main(String[] args) {
        LC0406_QueueReconstructionByHeight sol = new LC0406_QueueReconstructionByHeight();
        System.out.println(Arrays.deepToString(sol.reconstructQueue(new int[][]{{7,0},{4,4},{7,1},{5,0},{6,1},{5,2}})));
    }
}
""")
    ],
    5: [
        ("LC0436_FindRightInterval.java", "LC0436 Find Right Interval", """import java.util.*;

/**
 * Problem: 436. Find Right Interval
 * Difficulty: Medium
 * Category: Array, Binary Search, Sorting
 *
 * Algorithm:
 * Store (start, index) pairs in a TreeMap and query ceilingEntry(end) per interval.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0436_FindRightInterval {
    public int[] findRightInterval(int[][] intervals) {
        TreeMap<Integer, Integer> starts = new TreeMap<>();
        for (int i = 0; i < intervals.length; i++) starts.put(intervals[i][0], i);
        int[] res = new int[intervals.length];
        for (int i = 0; i < intervals.length; i++) {
            Map.Entry<Integer, Integer> e = starts.ceilingEntry(intervals[i][1]);
            res[i] = (e == null) ? -1 : e.getValue();
        }
        return res;
    }

    public static void main(String[] args) {
        LC0436_FindRightInterval sol = new LC0436_FindRightInterval();
        System.out.println(Arrays.toString(sol.findRightInterval(new int[][]{{3,4},{2,3},{1,2}}))); // [-1, 0, 1]
    }
}
"""),
        ("LC0506_RelativeRanks.java", "LC0506 Relative Ranks", """import java.util.*;

/**
 * Problem: 506. Relative Ranks
 * Difficulty: Easy
 * Category: Array, Sorting, Heap
 *
 * Algorithm:
 * Sort athlete indices descending by score and assign medals to top 3 ranks.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0506_RelativeRanks {
    public String[] findRelativeRanks(int[] score) {
        int n = score.length;
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        Arrays.sort(idx, (a, b) -> score[b] - score[a]);
        String[] res = new String[n];
        for (int r = 0; r < n; r++) {
            if (r == 0) res[idx[r]] = "Gold Medal";
            else if (r == 1) res[idx[r]] = "Silver Medal";
            else if (r == 2) res[idx[r]] = "Bronze Medal";
            else res[idx[r]] = String.valueOf(r + 1);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0506_RelativeRanks sol = new LC0506_RelativeRanks();
        System.out.println(Arrays.toString(sol.findRelativeRanks(new int[]{5, 4, 3, 2, 1})));
    }
}
"""),
        ("LC0670_MaximumSwap.java", "LC0670 Maximum Swap", """/**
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
"""),
        ("LC0860_LemonadeChange.java", "LC0860 Lemonade Change", """/**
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
"""),
        ("LC0881_BoatsToSavePeople.java", "LC0881 Boats to Save People", """import java.util.*;

/**
 * Problem: 881. Boats to Save People
 * Difficulty: Medium
 * Category: Array, Two Pointers, Greedy, Sorting
 *
 * Algorithm:
 * Sort weights ascending and greedily pair heaviest person with lightest person whenever sum <= limit.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0881_BoatsToSavePeople {
    public int numRescueBoats(int[] people, int limit) {
        Arrays.sort(people);
        int l = 0, r = people.length - 1, boats = 0;
        while (l <= r) {
            if (people[l] + people[r] <= limit) l++;
            r--;
            boats++;
        }
        return boats;
    }

    public static void main(String[] args) {
        LC0881_BoatsToSavePeople sol = new LC0881_BoatsToSavePeople();
        System.out.println(sol.numRescueBoats(new int[]{3,2,2,1}, 3)); // 3
    }
}
"""),
        ("LC0912_SortAnArray.java", "LC0912 Sort an Array", """import java.util.*;

/**
 * Problem: 912. Sort an Array
 * Difficulty: Medium
 * Category: Array, Divide and Conquer, Sorting, Merge Sort
 *
 * Algorithm:
 * Guaranteed O(N log N) bottom-up/top-down Merge Sort avoiding worst-case quicksort pivots.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0912_SortAnArray {
    public int[] sortArray(int[] nums) {
        mergeSort(nums, 0, nums.length - 1, new int[nums.length]);
        return nums;
    }

    private void mergeSort(int[] a, int lo, int hi, int[] tmp) {
        if (lo >= hi) return;
        int mid = lo + (hi - lo) / 2;
        mergeSort(a, lo, mid, tmp);
        mergeSort(a, mid + 1, hi, tmp);
        System.arraycopy(a, lo, tmp, lo, hi - lo + 1);
        int i = lo, j = mid + 1, k = lo;
        while (i <= mid && j <= hi) a[k++] = (tmp[i] <= tmp[j]) ? tmp[i++] : tmp[j++];
        while (i <= mid) a[k++] = tmp[i++];
    }

    public static void main(String[] args) {
        LC0912_SortAnArray sol = new LC0912_SortAnArray();
        System.out.println(Arrays.toString(sol.sortArray(new int[]{5,1,1,2,0,0})));
    }
}
""")
    ],
    6: [
        ("LC0945_MinIncrementMakeArrayUnique.java", "LC0945 Minimum Increment to Make Array Unique", """import java.util.*;

/**
 * Problem: 945. Minimum Increment to Make Array Unique
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting, Counting
 *
 * Algorithm:
 * Sort array and enforce nums[i] >= prev + 1 greedily, accumulating required increments.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0945_MinIncrementMakeArrayUnique {
    public int minIncrementForUnique(int[] nums) {
        Arrays.sort(nums);
        int moves = 0, need = 0;
        for (int n : nums) {
            if (n < need) moves += need - n;
            need = Math.max(need, n) + 1;
        }
        return moves;
    }

    public static void main(String[] args) {
        LC0945_MinIncrementMakeArrayUnique sol = new LC0945_MinIncrementMakeArrayUnique();
        System.out.println(sol.minIncrementForUnique(new int[]{3,2,1,2,1,7})); // 6
    }
}
"""),
        ("LC0948_BagOfTokens.java", "LC0948 Bag of Tokens", """import java.util.*;

/**
 * Problem: 948. Bag of Tokens
 * Difficulty: Medium
 * Category: Array, Two Pointers, Greedy, Sorting
 *
 * Algorithm:
 * Sort tokens; buy score greedily with cheapest tokens face-up and replenish power using largest token face-down.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0948_BagOfTokens {
    public int bagOfTokensScore(int[] tokens, int power) {
        Arrays.sort(tokens);
        int l = 0, r = tokens.length - 1, score = 0, maxScore = 0;
        while (l <= r) {
            if (power >= tokens[l]) { power -= tokens[l++]; maxScore = Math.max(maxScore, ++score); }
            else if (score > 0) { power += tokens[r--]; score--; }
            else break;
        }
        return maxScore;
    }

    public static void main(String[] args) {
        LC0948_BagOfTokens sol = new LC0948_BagOfTokens();
        System.out.println(sol.bagOfTokensScore(new int[]{100,200,300,400}, 200)); // 2
    }
}
"""),
        ("LC0986_IntervalListIntersections.java", "LC0986 Interval List Intersections", """import java.util.*;

/**
 * Problem: 986. Interval List Intersections
 * Difficulty: Medium
 * Category: Array, Two Pointers
 *
 * Algorithm:
 * Two pointers advance across sorted interval lists emitting [max(start), min(end)] whenever non-empty.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N + M)
 */
public class LC0986_IntervalListIntersections {
    public int[][] intervalIntersection(int[][] firstList, int[][] secondList) {
        List<int[]> res = new ArrayList<>();
        int i = 0, j = 0;
        while (i < firstList.length && j < secondList.length) {
            int lo = Math.max(firstList[i][0], secondList[j][0]);
            int hi = Math.min(firstList[i][1], secondList[j][1]);
            if (lo <= hi) res.add(new int[]{lo, hi});
            if (firstList[i][1] < secondList[j][1]) i++;
            else j++;
        }
        return res.toArray(new int[res.size()][]);
    }

    public static void main(String[] args) {
        LC0986_IntervalListIntersections sol = new LC0986_IntervalListIntersections();
        System.out.println(Arrays.deepToString(sol.intervalIntersection(new int[][]{{0,2},{5,10}}, new int[][]{{1,5},{8,12}})));
    }
}
"""),
        ("LC1005_MaximizeSumArrayKNegations.java", "LC1005 Maximize Sum Of Array After K Negations", """import java.util.*;

/**
 * Problem: 1005. Maximize Sum Of Array After K Negations
 * Difficulty: Easy
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort array flipping negative values first; if odd flips remain, negate the smallest absolute element.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1005_MaximizeSumArrayKNegations {
    public int largestSumAfterKNegations(int[] nums, int k) {
        Arrays.sort(nums);
        for (int i = 0; i < nums.length && k > 0 && nums[i] < 0; i++) {
            nums[i] = -nums[i];
            k--;
        }
        int sum = 0, min = Integer.MAX_VALUE;
        for (int n : nums) { sum += n; min = Math.min(min, n); }
        return sum - (k % 2) * 2 * min;
    }

    public static void main(String[] args) {
        LC1005_MaximizeSumArrayKNegations sol = new LC1005_MaximizeSumArrayKNegations();
        System.out.println(sol.largestSumAfterKNegations(new int[]{4,2,3}, 1)); // 5
    }
}
"""),
        ("LC1029_TwoCityScheduling.java", "LC1029 Two City Scheduling", """import java.util.*;

/**
 * Problem: 1029. Two City Scheduling
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort people by relative opportunity cost (costA - costB) ascending; send first half to A and rest to B.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1029_TwoCityScheduling {
    public int twoCitySchedCost(int[][] costs) {
        Arrays.sort(costs, Comparator.comparingInt(a -> a[0] - a[1]));
        int total = 0, half = costs.length / 2;
        for (int i = 0; i < half; i++) total += costs[i][0] + costs[i + half][1];
        return total;
    }

    public static void main(String[] args) {
        LC1029_TwoCityScheduling sol = new LC1029_TwoCityScheduling();
        System.out.println(sol.twoCitySchedCost(new int[][]{{10,20},{30,200},{400,50},{30,20}})); // 110
    }
}
"""),
        ("LC1094_CarPooling.java", "LC1094 Car Pooling", """/**
 * Problem: 1094. Car Pooling
 * Difficulty: Medium
 * Category: Array, Sorting, Heap, Simulation, Prefix Sum
 *
 * Algorithm:
 * Difference array across coordinates 0..1000 checking running prefix passenger count never exceeds capacity.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(1)
 */
public class LC1094_CarPooling {
    public boolean carPooling(int[][] trips, int capacity) {
        int[] diff = new int[1001];
        for (int[] t : trips) { diff[t[1]] += t[0]; diff[t[2]] -= t[0]; }
        int load = 0;
        for (int d : diff) {
            load += d;
            if (load > capacity) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC1094_CarPooling sol = new LC1094_CarPooling();
        System.out.println(sol.carPooling(new int[][]{{2,1,5},{3,3,7}}, 4)); // false
    }
}
""")
    ],
    7: [
        ("LC1288_RemoveCoveredIntervals.java", "LC1288 Remove Covered Intervals", """import java.util.*;

/**
 * Problem: 1288. Remove Covered Intervals
 * Difficulty: Medium
 * Category: Array, Sorting
 *
 * Algorithm:
 * Sort start ascending and end descending; increment surviving interval count only when right > maxEnd.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1288_RemoveCoveredIntervals {
    public int removeCoveredIntervals(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> a[0] != b[0] ? a[0] - b[0] : b[1] - a[1]);
        int count = 0, maxEnd = 0;
        for (int[] iv : intervals) {
            if (iv[1] > maxEnd) { count++; maxEnd = iv[1]; }
        }
        return count;
    }

    public static void main(String[] args) {
        LC1288_RemoveCoveredIntervals sol = new LC1288_RemoveCoveredIntervals();
        System.out.println(sol.removeCoveredIntervals(new int[][]{{1,4},{3,6},{2,8}})); // 2
    }
}
"""),
        ("LC1353_MaxNumberOfEventsAttended.java", "LC1353 Maximum Number of Events That Can Be Attended", """import java.util.*;

/**
 * Problem: 1353. Maximum Number of Events That Can Be Attended
 * Difficulty: Medium
 * Category: Array, Greedy, Sorting, Heap
 *
 * Algorithm:
 * Sort events by start day; on each active day add newly available ends to min-heap, purge expired, and attend earliest deadline.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC1353_MaxNumberOfEventsAttended {
    public int maxEvents(int[][] events) {
        Arrays.sort(events, Comparator.comparingInt(a -> a[0]));
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        int i = 0, day = 0, attended = 0, n = events.length;
        while (i < n || !pq.isEmpty()) {
            if (pq.isEmpty()) day = events[i][0];
            while (i < n && events[i][0] <= day) pq.offer(events[i++][1]);
            while (!pq.isEmpty() && pq.peek() < day) pq.poll();
            if (!pq.isEmpty()) { pq.poll(); attended++; day++; }
        }
        return attended;
    }

    public static void main(String[] args) {
        LC1353_MaxNumberOfEventsAttended sol = new LC1353_MaxNumberOfEventsAttended();
        System.out.println(sol.maxEvents(new int[][]{{1,2},{2,3},{3,4}})); // 3
    }
}
"""),
        ("LC1405_LongestHappyString.java", "LC1405 Longest Happy String", """import java.util.*;

/**
 * Problem: 1405. Longest Happy String
 * Difficulty: Medium
 * Category: String, Greedy, Heap
 *
 * Algorithm:
 * Max-heap always emits the highest-count letter unless trailing two characters match it, using second-best otherwise.
 *
 * Time Complexity: O(A + B + C)
 * Space Complexity: O(1)
 */
public class LC1405_LongestHappyString {
    public String longestDiverseString(int a, int b, int c) {
        PriorityQueue<int[]> pq = new PriorityQueue<>((x, y) -> y[0] - x[0]);
        if (a > 0) pq.offer(new int[]{a, 'a'});
        if (b > 0) pq.offer(new int[]{b, 'b'});
        if (c > 0) pq.offer(new int[]{c, 'c'});
        StringBuilder sb = new StringBuilder();
        while (!pq.isEmpty()) {
            int[] first = pq.poll();
            int len = sb.length();
            if (len >= 2 && sb.charAt(len - 1) == first[1] && sb.charAt(len - 2) == first[1]) {
                if (pq.isEmpty()) break;
                int[] second = pq.poll();
                sb.append((char) second[1]);
                if (--second[0] > 0) pq.offer(second);
                pq.offer(first);
            } else {
                sb.append((char) first[1]);
                if (--first[0] > 0) pq.offer(first);
            }
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC1405_LongestHappyString sol = new LC1405_LongestHappyString();
        System.out.println(sol.longestDiverseString(1, 1, 7)); // ccaccbcc
    }
}
"""),
        ("LC1481_LeastUniqueIntsAfterKRemovals.java", "LC1481 Least Number of Unique Integers after K Removals", """import java.util.*;

/**
 * Problem: 1481. Least Number of Unique Integers after K Removals
 * Difficulty: Medium
 * Category: Array, Hash Table, Greedy, Sorting, Counting
 *
 * Algorithm:
 * Sort unique value frequencies ascending and delete smallest groups within budget k.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC1481_LeastUniqueIntsAfterKRemovals {
    public int findLeastNumOfUniqueInts(int[] arr, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : arr) freq.merge(x, 1, Integer::sum);
        List<Integer> counts = new ArrayList<>(freq.values());
        Collections.sort(counts);
        int removed = 0;
        for (int c : counts) {
            if (k >= c) { k -= c; removed++; }
            else break;
        }
        return counts.size() - removed;
    }

    public static void main(String[] args) {
        LC1481_LeastUniqueIntsAfterKRemovals sol = new LC1481_LeastUniqueIntsAfterKRemovals();
        System.out.println(sol.findLeastNumOfUniqueInts(new int[]{4,3,1,1,3,3,2}, 3)); // 2
    }
}
"""),
        ("LC1642_FurthestBuildingYouCanReach.java", "LC1642 Furthest Building You Can Reach", """import java.util.*;

/**
 * Problem: 1642. Furthest Building You Can Reach
 * Difficulty: Medium
 * Category: Array, Greedy, Heap
 *
 * Algorithm:
 * Allocate ladders to largest climbs lazily via size-ladders min-heap; pay excess climbs from bricks budget.
 *
 * Time Complexity: O(N log L)
 * Space Complexity: O(L)
 */
public class LC1642_FurthestBuildingYouCanReach {
    public int furthestBuilding(int[] heights, int bricks, int ladders) {
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        for (int i = 0; i < heights.length - 1; i++) {
            int climb = heights[i + 1] - heights[i];
            if (climb > 0) {
                minHeap.offer(climb);
                if (minHeap.size() > ladders) bricks -= minHeap.poll();
                if (bricks < 0) return i;
            }
        }
        return heights.length - 1;
    }

    public static void main(String[] args) {
        LC1642_FurthestBuildingYouCanReach sol = new LC1642_FurthestBuildingYouCanReach();
        System.out.println(sol.furthestBuilding(new int[]{4,2,7,6,9,14,12}, 5, 1)); // 4
    }
}
"""),
        ("LC1710_MaximumUnitsOnATruck.java", "LC1710 Maximum Units on a Truck", """import java.util.*;

/**
 * Problem: 1710. Maximum Units on a Truck
 * Difficulty: Easy
 * Category: Array, Greedy, Sorting
 *
 * Algorithm:
 * Sort box types descending by unitsPerBox and load full capacity greedily.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC1710_MaximumUnitsOnATruck {
    public int maximumUnits(int[][] boxTypes, int truckSize) {
        Arrays.sort(boxTypes, (a, b) -> b[1] - a[1]);
        int units = 0;
        for (int[] bt : boxTypes) {
            int take = Math.min(truckSize, bt[0]);
            units += take * bt[1];
            truckSize -= take;
            if (truckSize == 0) break;
        }
        return units;
    }

    public static void main(String[] args) {
        LC1710_MaximumUnitsOnATruck sol = new LC1710_MaximumUnitsOnATruck();
        System.out.println(sol.maximumUnits(new int[][]{{1,3},{2,2},{3,1}}, 4)); // 8
    }
}
""")
    ]
}

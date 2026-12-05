WEEK_NUM = 14
WEEK_THEME = "Design, Data Structures & Geometry"

DAYS = {
    1: [
        ("LC0149_MaxPointsOnALine.java", "LC0149 Max Points on a Line", """import java.util.*;

/**
 * Problem: 149. Max Points on a Line
 * Difficulty: Hard
 * Category: Array, Hash Table, Math, Geometry
 *
 * Algorithm:
 * Fix anchor point i and normalize rational slope fractions (dy / g, dx / g) into HashMap to count collinear points.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0149_MaxPointsOnALine {
    public int maxPoints(int[][] points) {
        int n = points.length;
        if (n <= 2) return n;
        int best = 2;
        for (int i = 0; i < n; i++) {
            Map<String, Integer> slopes = new HashMap<>();
            for (int j = i + 1; j < n; j++) {
                int dx = points[j][0] - points[i][0], dy = points[j][1] - points[i][1];
                int g = gcd(Math.abs(dx), Math.abs(dy));
                dx /= g; dy /= g;
                if (dx < 0 || (dx == 0 && dy < 0)) { dx = -dx; dy = -dy; }
                String key = dy + "/" + dx;
                best = Math.max(best, slopes.merge(key, 1, Integer::sum) + 1);
            }
        }
        return best;
    }

    private int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }

    public static void main(String[] args) {
        LC0149_MaxPointsOnALine sol = new LC0149_MaxPointsOnALine();
        System.out.println(sol.maxPoints(new int[][]{{1,1},{2,2},{3,3}})); // 3
    }
}
"""),
        ("LC0172_FactorialTrailingZeroes.java", "LC0172 Factorial Trailing Zeroes", """/**
 * Problem: 172. Factorial Trailing Zeroes
 * Difficulty: Medium
 * Category: Math
 *
 * Algorithm:
 * Count prime factor 5 multiplicity in n! by summing floor(n / 5^k) iteratively.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0172_FactorialTrailingZeroes {
    public int trailingZeroes(int n) {
        int zeros = 0;
        while (n > 0) { n /= 5; zeros += n; }
        return zeros;
    }

    public static void main(String[] args) {
        LC0172_FactorialTrailingZeroes sol = new LC0172_FactorialTrailingZeroes();
        System.out.println(sol.trailingZeroes(25)); // 6
    }
}
"""),
        ("LC0223_RectangleArea.java", "LC0223 Rectangle Area", """/**
 * Problem: 223. Rectangle Area
 * Difficulty: Medium
 * Category: Math, Geometry
 *
 * Algorithm:
 * Sum individual rectangle areas and subtract positive X-overlap * Y-overlap intersection.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0223_RectangleArea {
    public int computeArea(int ax1, int ay1, int ax2, int ay2, int bx1, int by1, int bx2, int by2) {
        int a1 = (ax2 - ax1) * (ay2 - ay1);
        int a2 = (bx2 - bx1) * (by2 - by1);
        int ox = Math.max(0, Math.min(ax2, bx2) - Math.max(ax1, bx1));
        int oy = Math.max(0, Math.min(ay2, by2) - Math.max(ay1, by1));
        return a1 + a2 - ox * oy;
    }

    public static void main(String[] args) {
        LC0223_RectangleArea sol = new LC0223_RectangleArea();
        System.out.println(sol.computeArea(-3, 0, 3, 4, 0, -1, 9, 2)); // 45
    }
}
"""),
        ("LC0233_NumberOfDigitOne.java", "LC0233 Number of Digit One", """/**
 * Problem: 233. Number of Digit One
 * Difficulty: Hard
 * Category: Math, Dynamic Programming, Recursion
 *
 * Algorithm:
 * Positional digit counting per power of ten factor = 10^k breaking number into higher, cur, and lower parts.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0233_NumberOfDigitOne {
    public int countDigitOne(int n) {
        long count = 0;
        for (long f = 1; f <= n; f *= 10) {
            long high = n / (f * 10), cur = (n / f) % 10, low = n % f;
            if (cur == 0) count += high * f;
            else if (cur == 1) count += high * f + low + 1;
            else count += (high + 1) * f;
        }
        return (int) count;
    }

    public static void main(String[] args) {
        LC0233_NumberOfDigitOne sol = new LC0233_NumberOfDigitOne();
        System.out.println(sol.countDigitOne(13)); // 6
    }
}
"""),
        ("LC0258_AddDigits.java", "LC0258 Add Digits", """/**
 * Problem: 258. Add Digits
 * Difficulty: Easy
 * Category: Math, Simulation, Number Theory
 *
 * Algorithm:
 * Closed-form digital root congruence 1 + (num - 1) % 9 for positive integers in O(1) time.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0258_AddDigits {
    public int addDigits(int num) {
        return num == 0 ? 0 : 1 + (num - 1) % 9;
    }

    public static void main(String[] args) {
        LC0258_AddDigits sol = new LC0258_AddDigits();
        System.out.println(sol.addDigits(38)); // 2
    }
}
"""),
        ("LC0284_PeekingIterator.java", "LC0284 Peeking Iterator", """import java.util.*;

/**
 * Problem: 284. Peeking Iterator
 * Difficulty: Medium
 * Category: Array, Design, Iterator
 *
 * Algorithm:
 * Cache one-step lookahead element eagerly from underlying Iterator<Integer>.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0284_PeekingIterator implements Iterator<Integer> {
    private final Iterator<Integer> it;
    private Integer nextVal;

    public LC0284_PeekingIterator(Iterator<Integer> iterator) {
        this.it = iterator;
        this.nextVal = it.hasNext() ? it.next() : null;
    }

    public Integer peek() { return nextVal; }

    @Override
    public Integer next() {
        Integer cur = nextVal;
        nextVal = it.hasNext() ? it.next() : null;
        return cur;
    }

    @Override
    public boolean hasNext() { return nextVal != null; }

    public static void main(String[] args) {
        LC0284_PeekingIterator pi = new LC0284_PeekingIterator(Arrays.asList(1, 2, 3).iterator());
        System.out.println(pi.next() + "," + pi.peek() + "," + pi.next()); // 1,2,2
    }
}
""")
    ],
    2: [
        ("LC0292_NimGame.java", "LC0292 Nim Game", """/**
 * Problem: 292. Nim Game
 * Difficulty: Easy
 * Category: Math, Brainteaser, Game Theory
 *
 * Algorithm:
 * First player wins iff n is not divisible by 4 (losing positions occur solely at multiples of 4).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0292_NimGame {
    public boolean canWinNim(int n) {
        return n % 4 != 0;
    }

    public static void main(String[] args) {
        LC0292_NimGame sol = new LC0292_NimGame();
        System.out.println(sol.canWinNim(4)); // false
        System.out.println(sol.canWinNim(5)); // true
    }
}
"""),
        ("LC0307_RangeSumQueryMutable.java", "LC0307 Range Sum Query - Mutable", """/**
 * Problem: 307. Range Sum Query - Mutable
 * Difficulty: Medium
 * Category: Array, Design, Binary Indexed Tree, Segment Tree
 *
 * Algorithm:
 * Binary Indexed Tree (Fenwick Tree) supporting O(log N) point updates and O(log N) range sum queries.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(N)
 */
public class LC0307_RangeSumQueryMutable {
    private final int[] bit, nums;

    public LC0307_RangeSumQueryMutable(int[] nums) {
        this.nums = new int[nums.length];
        this.bit = new int[nums.length + 1];
        for (int i = 0; i < nums.length; i++) update(i, nums[i]);
    }

    public void update(int index, int val) {
        int delta = val - nums[index];
        nums[index] = val;
        for (int i = index + 1; i < bit.length; i += i & -i) bit[i] += delta;
    }

    private int prefix(int i) {
        int s = 0;
        for (i++; i > 0; i -= i & -i) s += bit[i];
        return s;
    }

    public int sumRange(int left, int right) {
        return prefix(right) - (left == 0 ? 0 : prefix(left - 1));
    }

    public static void main(String[] args) {
        LC0307_RangeSumQueryMutable numArr = new LC0307_RangeSumQueryMutable(new int[]{1, 3, 5});
        System.out.println(numArr.sumRange(0, 2)); // 9
        numArr.update(1, 2);
        System.out.println(numArr.sumRange(0, 2)); // 8
    }
}
"""),
        ("LC0313_SuperUglyNumber.java", "LC0313 Super Ugly Number", """import java.util.*;

/**
 * Problem: 313. Super Ugly Number
 * Difficulty: Medium
 * Category: Array, Math, Dynamic Programming
 *
 * Algorithm:
 * Maintain k prime pointer indices over DP sequence advancing all pointers matching step minimum.
 *
 * Time Complexity: O(N * K)
 * Space Complexity: O(N + K)
 */
public class LC0313_SuperUglyNumber {
    public int nthSuperUglyNumber(int n, int[] primes) {
        long[] dp = new long[n];
        dp[0] = 1;
        int k = primes.length;
        int[] ptr = new int[k];
        for (int i = 1; i < n; i++) {
            long min = Long.MAX_VALUE;
            for (int j = 0; j < k; j++) min = Math.min(min, dp[ptr[j]] * primes[j]);
            dp[i] = min;
            for (int j = 0; j < k; j++) if (dp[ptr[j]] * primes[j] == min) ptr[j]++;
        }
        return (int) dp[n - 1];
    }

    public static void main(String[] args) {
        LC0313_SuperUglyNumber sol = new LC0313_SuperUglyNumber();
        System.out.println(sol.nthSuperUglyNumber(12, new int[]{2, 7, 13, 19})); // 32
    }
}
"""),
        ("LC0315_CountSmallerNumbersAfterSelf.java", "LC0315 Count of Smaller Numbers After Self", """import java.util.*;

/**
 * Problem: 315. Count of Smaller Numbers After Self
 * Difficulty: Hard
 * Category: Array, Binary Search, Divide and Conquer, Binary Indexed Tree, Merge Sort
 *
 * Algorithm:
 * Merge Sort over index array accumulating right-half inversion jumps whenever left element merges.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0315_CountSmallerNumbersAfterSelf {
    public List<Integer> countSmaller(int[] nums) {
        int n = nums.length;
        int[] idx = new int[n], tmp = new int[n], counts = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        mergeSort(nums, idx, tmp, counts, 0, n - 1);
        List<Integer> res = new ArrayList<>();
        for (int c : counts) res.add(c);
        return res;
    }

    private void mergeSort(int[] nums, int[] idx, int[] tmp, int[] counts, int lo, int hi) {
        if (lo >= hi) return;
        int mid = lo + (hi - lo) / 2;
        mergeSort(nums, idx, tmp, counts, lo, mid);
        mergeSort(nums, idx, tmp, counts, mid + 1, hi);
        System.arraycopy(idx, lo, tmp, lo, hi - lo + 1);
        int i = lo, j = mid + 1, k = lo, rightSmall = 0;
        while (i <= mid && j <= hi) {
            if (nums[tmp[j]] < nums[tmp[i]]) { rightSmall++; idx[k++] = tmp[j++]; }
            else { counts[tmp[i]] += rightSmall; idx[k++] = tmp[i++]; }
        }
        while (i <= mid) { counts[tmp[i]] += rightSmall; idx[k++] = tmp[i++]; }
        while (j <= hi) idx[k++] = tmp[j++];
    }

    public static void main(String[] args) {
        LC0315_CountSmallerNumbersAfterSelf sol = new LC0315_CountSmallerNumbersAfterSelf();
        System.out.println(sol.countSmaller(new int[]{5, 2, 6, 1})); // [2, 1, 1, 0]
    }
}
"""),
        ("LC0319_BulbSwitcher.java", "LC0319 Bulb Switcher", """/**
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
"""),
        ("LC0326_PowerOfThree.java", "LC0326 Power of Three", """/**
 * Problem: 326. Power of Three
 * Difficulty: Easy
 * Category: Math, Recursion
 *
 * Algorithm:
 * Largest signed 32-bit power of three is 3^19 = 1162261467; check divisibility directly in O(1).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0326_PowerOfThree {
    public boolean isPowerOfThree(int n) {
        return n > 0 && 1162261467 % n == 0;
    }

    public static void main(String[] args) {
        LC0326_PowerOfThree sol = new LC0326_PowerOfThree();
        System.out.println(sol.isPowerOfThree(27)); // true
        System.out.println(sol.isPowerOfThree(0));  // false
    }
}
""")
    ],
    3: [
        ("LC0346_MovingAverageDataStream.java", "LC0346 Moving Average from Data Stream", """import java.util.*;

/**
 * Problem: 346. Moving Average from Data Stream
 * Difficulty: Easy
 * Category: Array, Design, Queue, Data Stream
 *
 * Algorithm:
 * Circular ring queue maintaining rolling window sum in strict O(1) per next() update.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0346_MovingAverageDataStream {
    private final int[] win;
    private int head = 0, count = 0;
    private double sum = 0;

    public LC0346_MovingAverageDataStream(int size) { win = new int[size]; }

    public double next(int val) {
        if (count == win.length) sum -= win[head];
        else count++;
        win[head] = val;
        sum += val;
        head = (head + 1) % win.length;
        return sum / count;
    }

    public static void main(String[] args) {
        LC0346_MovingAverageDataStream m = new LC0346_MovingAverageDataStream(3);
        System.out.println(m.next(1) + "," + m.next(10) + "," + m.next(3) + "," + m.next(5));
    }
}
"""),
        ("LC0365_WaterAndJugProblem.java", "LC0365 Water and Jug Problem", """/**
 * Problem: 365. Water and Jug Problem
 * Difficulty: Medium
 * Category: Math, Depth-First Search, Breadth-First Search
 *
 * Algorithm:
 * Bezout's identity confirms target is measurable iff target <= x + y and target % gcd(x, y) == 0.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(1)
 */
public class LC0365_WaterAndJugProblem {
    public boolean canMeasureWater(int x, int y, int target) {
        if (target == 0) return true;
        if (x + y < target) return false;
        return target % gcd(x, y) == 0;
    }

    private int gcd(int a, int b) { return b == 0 ? a : gcd(b, a % b); }

    public static void main(String[] args) {
        LC0365_WaterAndJugProblem sol = new LC0365_WaterAndJugProblem();
        System.out.println(sol.canMeasureWater(3, 5, 4)); // true
    }
}
"""),
        ("LC0380_InsertDeleteGetRandomO1.java", "LC0380 Insert Delete GetRandom O(1)", """import java.util.*;

/**
 * Problem: 380. Insert Delete GetRandom O(1)
 * Difficulty: Medium
 * Category: Array, Hash Table, Math, Design, Randomized
 *
 * Algorithm:
 * Dynamic ArrayList paired with value->index HashMap; remove swaps element with tail in O(1).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0380_InsertDeleteGetRandomO1 {
    private final List<Integer> list = new ArrayList<>();
    private final Map<Integer, Integer> idx = new HashMap<>();
    private final Random rand = new Random();

    public boolean insert(int val) {
        if (idx.containsKey(val)) return false;
        idx.put(val, list.size());
        list.add(val);
        return true;
    }

    public boolean remove(int val) {
        Integer pos = idx.remove(val);
        if (pos == null) return false;
        int last = list.remove(list.size() - 1);
        if (pos < list.size()) {
            list.set(pos, last);
            idx.put(last, pos);
        }
        return true;
    }

    public int getRandom() { return list.get(rand.nextInt(list.size())); }

    public static void main(String[] args) {
        LC0380_InsertDeleteGetRandomO1 rs = new LC0380_InsertDeleteGetRandomO1();
        rs.insert(1); rs.insert(2); rs.remove(1);
        System.out.println(rs.getRandom()); // 2
    }
}
"""),
        ("LC0381_InsertDeleteGetRandomDups.java", "LC0381 Insert Delete GetRandom O(1) - Duplicates allowed", """import java.util.*;

/**
 * Problem: 381. Insert Delete GetRandom O(1) - Duplicates allowed
 * Difficulty: Hard
 * Category: Array, Hash Table, Math, Design, Randomized
 *
 * Algorithm:
 * Map each value to a LinkedHashSet of list positions; O(1) removal swaps deleted index with tail index set.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0381_InsertDeleteGetRandomDups {
    private final List<Integer> list = new ArrayList<>();
    private final Map<Integer, Set<Integer>> locs = new HashMap<>();
    private final Random rand = new Random();

    public boolean insert(int val) {
        locs.computeIfAbsent(val, k -> new LinkedHashSet<>()).add(list.size());
        list.add(val);
        return locs.get(val).size() == 1;
    }

    public boolean remove(int val) {
        Set<Integer> set = locs.get(val);
        if (set == null || set.isEmpty()) return false;
        int removeIdx = set.iterator().next();
        set.remove(removeIdx);
        int lastIdx = list.size() - 1, lastVal = list.get(lastIdx);
        if (removeIdx < lastIdx) {
            list.set(removeIdx, lastVal);
            locs.get(lastVal).remove(lastIdx);
            locs.get(lastVal).add(removeIdx);
        }
        list.remove(lastIdx);
        return true;
    }

    public int getRandom() { return list.get(rand.nextInt(list.size())); }

    public static void main(String[] args) {
        LC0381_InsertDeleteGetRandomDups col = new LC0381_InsertDeleteGetRandomDups();
        System.out.println(col.insert(1) + "," + col.insert(1) + "," + col.remove(1));
    }
}
"""),
        ("LC0382_LinkedListRandomNode.java", "LC0382 Linked List Random Node", """import java.util.*;

/**
 * Problem: 382. Linked List Random Node
 * Difficulty: Medium
 * Category: Linked List, Math, Reservoir Sampling, Randomized
 *
 * Algorithm:
 * Single-pass Reservoir Sampling picking node i with probability 1/i without measuring list length beforehand.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0382_LinkedListRandomNode {
    public static class ListNode { int val; ListNode next; ListNode(int v){val=v;} }
    private final ListNode head;
    private final Random rand = new Random();

    public LC0382_LinkedListRandomNode(ListNode head) { this.head = head; }

    public int getRandom() {
        int chosen = 0, i = 1;
        for (ListNode c = head; c != null; c = c.next, i++) {
            if (rand.nextInt(i) == 0) chosen = c.val;
        }
        return chosen;
    }

    public static void main(String[] args) {
        ListNode a = new ListNode(1); a.next = new ListNode(2); a.next.next = new ListNode(3);
        System.out.println(new LC0382_LinkedListRandomNode(a).getRandom());
    }
}
"""),
        ("LC0398_RandomPickIndex.java", "LC0398 Random Pick Index", """import java.util.*;

/**
 * Problem: 398. Random Pick Index
 * Difficulty: Medium
 * Category: Hash Table, Math, Reservoir Sampling, Randomized
 *
 * Algorithm:
 * Pre-index occurrences of each value into Map<Integer, List<Integer>> for O(1) uniform random selection.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0398_RandomPickIndex {
    private final Map<Integer, List<Integer>> map = new HashMap<>();
    private final Random rand = new Random();

    public LC0398_RandomPickIndex(int[] nums) {
        for (int i = 0; i < nums.length; i++) map.computeIfAbsent(nums[i], k -> new ArrayList<>()).add(i);
    }

    public int pick(int target) {
        List<Integer> idxs = map.get(target);
        return idxs.get(rand.nextInt(idxs.size()));
    }

    public static void main(String[] args) {
        LC0398_RandomPickIndex sol = new LC0398_RandomPickIndex(new int[]{1, 2, 3, 3, 3});
        System.out.println(sol.pick(3));
    }
}
""")
    ],
    4: [
        ("LC0412_FizzBuzz.java", "LC0412 Fizz Buzz", """import java.util.*;

/**
 * Problem: 412. Fizz Buzz
 * Difficulty: Easy
 * Category: Math, String, Simulation
 *
 * Algorithm:
 * Check divisibility by 15, 3, and 5 across 1..n building string outputs cleanly.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0412_FizzBuzz {
    public List<String> fizzBuzz(int n) {
        List<String> res = new ArrayList<>();
        for (int i = 1; i <= n; i++) {
            if (i % 15 == 0) res.add("FizzBuzz");
            else if (i % 3 == 0) res.add("Fizz");
            else if (i % 5 == 0) res.add("Buzz");
            else res.add(String.valueOf(i));
        }
        return res;
    }

    public static void main(String[] args) {
        LC0412_FizzBuzz sol = new LC0412_FizzBuzz();
        System.out.println(sol.fizzBuzz(5));
    }
}
"""),
        ("LC0453_MinMovesEqualArrayElements.java", "LC0453 Minimum Moves to Equal Array Elements", """/**
 * Problem: 453. Minimum Moves to Equal Array Elements
 * Difficulty: Medium
 * Category: Array, Math
 *
 * Algorithm:
 * Incrementing n - 1 elements is equivalent to decrementing 1 element; total moves = sum(nums[i] - min).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0453_MinMovesEqualArrayElements {
    public int minMoves(int[] nums) {
        int min = Integer.MAX_VALUE;
        for (int n : nums) min = Math.min(min, n);
        int moves = 0;
        for (int n : nums) moves += n - min;
        return moves;
    }

    public static void main(String[] args) {
        LC0453_MinMovesEqualArrayElements sol = new LC0453_MinMovesEqualArrayElements();
        System.out.println(sol.minMoves(new int[]{1, 2, 3})); // 3
    }
}
"""),
        ("LC0454_FourSumII.java", "LC0454 4Sum II", """import java.util.*;

/**
 * Problem: 454. 4Sum II
 * Difficulty: Medium
 * Category: Array, Hash Table
 *
 * Algorithm:
 * Meet-in-the-middle HashMap counting pairwise sums A[i] + B[j], then querying negated C[k] + D[l].
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0454_FourSumII {
    public int fourSumCount(int[] nums1, int[] nums2, int[] nums3, int[] nums4) {
        Map<Integer, Integer> sums = new HashMap<>();
        for (int a : nums1) for (int b : nums2) sums.merge(a + b, 1, Integer::sum);
        int count = 0;
        for (int c : nums3) for (int d : nums4) count += sums.getOrDefault(-(c + d), 0);
        return count;
    }

    public static void main(String[] args) {
        LC0454_FourSumII sol = new LC0454_FourSumII();
        System.out.println(sol.fourSumCount(new int[]{1,2}, new int[]{-2,-1}, new int[]{-1,2}, new int[]{0,2})); // 2
    }
}
"""),
        ("LC0460_LFUCache.java", "LC0460 LFU Cache", """import java.util.*;

/**
 * Problem: 460. LFU Cache
 * Difficulty: Hard
 * Category: Hash Table, Linked List, Design, Doubly-Linked List
 *
 * Algorithm:
 * Combine key->value, key->freq, and freq->LinkedHashSet buckets to evict least frequently used keys in O(1).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(C)
 */
public class LC0460_LFUCache {
    private final int cap;
    private int minFreq = 0;
    private final Map<Integer, Integer> vals = new HashMap<>();
    private final Map<Integer, Integer> freqs = new HashMap<>();
    private final Map<Integer, LinkedHashSet<Integer>> buckets = new HashMap<>();

    public LC0460_LFUCache(int capacity) { this.cap = capacity; }

    public int get(int key) {
        if (!vals.containsKey(key)) return -1;
        bump(key);
        return vals.get(key);
    }

    public void put(int key, int value) {
        if (cap <= 0) return;
        if (vals.containsKey(key)) { vals.put(key, value); bump(key); return; }
        if (vals.size() == cap) {
            LinkedHashSet<Integer> minSet = buckets.get(minFreq);
            int evict = minSet.iterator().next();
            minSet.remove(evict); vals.remove(evict); freqs.remove(evict);
        }
        vals.put(key, value); freqs.put(key, 1); minFreq = 1;
        buckets.computeIfAbsent(1, k -> new LinkedHashSet<>()).add(key);
    }

    private void bump(int key) {
        int f = freqs.get(key);
        freqs.put(key, f + 1);
        buckets.get(f).remove(key);
        if (f == minFreq && buckets.get(f).isEmpty()) minFreq++;
        buckets.computeIfAbsent(f + 1, k -> new LinkedHashSet<>()).add(key);
    }

    public static void main(String[] args) {
        LC0460_LFUCache lfu = new LC0460_LFUCache(2);
        lfu.put(1, 1); lfu.put(2, 2);
        System.out.println(lfu.get(1)); // 1
        lfu.put(3, 3);
        System.out.println(lfu.get(2)); // -1
    }
}
"""),
        ("LC0462_MinMovesEqualArrayElementsII.java", "LC0462 Minimum Moves to Equal Array Elements II", """import java.util.*;

/**
 * Problem: 462. Minimum Moves to Equal Array Elements II
 * Difficulty: Medium
 * Category: Array, Math, Sorting
 *
 * Algorithm:
 * Median minimizes L1 deviation; sum paired differences nums[r] - nums[l] after sorting.
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0462_MinMovesEqualArrayElementsII {
    public int minMoves2(int[] nums) {
        Arrays.sort(nums);
        int l = 0, r = nums.length - 1, moves = 0;
        while (l < r) moves += nums[r--] - nums[l++];
        return moves;
    }

    public static void main(String[] args) {
        LC0462_MinMovesEqualArrayElementsII sol = new LC0462_MinMovesEqualArrayElementsII();
        System.out.println(sol.minMoves2(new int[]{1, 10, 2, 9})); // 16
    }
}
"""),
        ("LC0470_ImplementRand10UsingRand7.java", "LC0470 Implement Rand10() Using Rand7()", """import java.util.*;

/**
 * Problem: 470. Implement Rand10() Using Rand7()
 * Difficulty: Medium
 * Category: Math, Rejection Sampling, Randomized
 *
 * Algorithm:
 * Rejection sampling mapping (rand7() - 1) * 7 + rand7() onto [1..40] modulo 10 for exact uniformity.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0470_ImplementRand10UsingRand7 {
    private final Random rng = new Random();
    private int rand7() { return rng.nextInt(7) + 1; }

    public int rand10() {
        while (true) {
            int val = (rand7() - 1) * 7 + rand7();
            if (val <= 40) return (val - 1) % 10 + 1;
        }
    }

    public static void main(String[] args) {
        LC0470_ImplementRand10UsingRand7 sol = new LC0470_ImplementRand10UsingRand7();
        System.out.println(sol.rand10());
    }
}
""")
    ],
    5: [
        ("LC0492_ConstructTheRectangle.java", "LC0492 Construct the Rectangle", """import java.util.*;

/**
 * Problem: 492. Construct the Rectangle
 * Difficulty: Easy
 * Category: Math
 *
 * Algorithm:
 * Search downward from floor(sqrt(area)) for the largest integer width W dividing area evenly.
 *
 * Time Complexity: O(sqrt N)
 * Space Complexity: O(1)
 */
public class LC0492_ConstructTheRectangle {
    public int[] constructRectangle(int area) {
        int w = (int) Math.sqrt(area);
        while (area % w != 0) w--;
        return new int[]{area / w, w};
    }

    public static void main(String[] args) {
        LC0492_ConstructTheRectangle sol = new LC0492_ConstructTheRectangle();
        System.out.println(Arrays.toString(sol.constructRectangle(122122)));
    }
}
"""),
        ("LC0593_ValidSquare.java", "LC0593 Valid Square", """import java.util.*;

/**
 * Problem: 593. Valid Square
 * Difficulty: Medium
 * Category: Math, Geometry
 *
 * Algorithm:
 * Compute all 6 pairwise squared distances and sort: valid square requires 4 equal positive sides and 2 equal diagonals.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0593_ValidSquare {
    public boolean validSquare(int[] p1, int[] p2, int[] p3, int[] p4) {
        int[][] pts = {p1, p2, p3, p4};
        int[] d = new int[6];
        int k = 0;
        for (int i = 0; i < 4; i++)
            for (int j = i + 1; j < 4; j++)
                d[k++] = (pts[i][0] - pts[j][0]) * (pts[i][0] - pts[j][0]) + (pts[i][1] - pts[j][1]) * (pts[i][1] - pts[j][1]);
        Arrays.sort(d);
        return d[0] > 0 && d[0] == d[3] && d[4] == d[5] && d[4] == 2 * d[0];
    }

    public static void main(String[] args) {
        LC0593_ValidSquare sol = new LC0593_ValidSquare();
        System.out.println(sol.validSquare(new int[]{0,0}, new int[]{1,1}, new int[]{1,0}, new int[]{0,1})); // true
    }
}
"""),
        ("LC0628_MaxProductOfThreeNumbers.java", "LC0628 Maximum Product of Three Numbers", """import java.util.*;

/**
 * Problem: 628. Maximum Product of Three Numbers
 * Difficulty: Easy
 * Category: Array, Math, Sorting
 *
 * Algorithm:
 * Answer is max of (largest 3 elements) or (smallest 2 negatives * largest positive).
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(1)
 */
public class LC0628_MaxProductOfThreeNumbers {
    public int maximumProduct(int[] nums) {
        Arrays.sort(nums);
        int n = nums.length;
        return Math.max(nums[n - 1] * nums[n - 2] * nums[n - 3], nums[0] * nums[1] * nums[n - 1]);
    }

    public static void main(String[] args) {
        LC0628_MaxProductOfThreeNumbers sol = new LC0628_MaxProductOfThreeNumbers();
        System.out.println(sol.maximumProduct(new int[]{-100, -98, -1, 2, 3, 4})); // 39200
    }
}
"""),
        ("LC0633_SumOfSquareNumbers.java", "LC0633 Sum of Square Numbers", """/**
 * Problem: 633. Sum of Square Numbers
 * Difficulty: Medium
 * Category: Math, Two Pointers, Binary Search
 *
 * Algorithm:
 * Two pointers l = 0, r = floor(sqrt(c)) inward using long arithmetic comparing l^2 + r^2 against c.
 *
 * Time Complexity: O(sqrt C)
 * Space Complexity: O(1)
 */
public class LC0633_SumOfSquareNumbers {
    public boolean judgeSquareSum(int c) {
        long l = 0, r = (long) Math.sqrt(c);
        while (l <= r) {
            long sum = l * l + r * r;
            if (sum == c) return true;
            if (sum < c) l++; else r--;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0633_SumOfSquareNumbers sol = new LC0633_SumOfSquareNumbers();
        System.out.println(sol.judgeSquareSum(5)); // true
    }
}
"""),
        ("LC0705_DesignHashSet.java", "LC0705 Design HashSet", """import java.util.*;

/**
 * Problem: 705. Design HashSet
 * Difficulty: Easy
 * Category: Array, Hash Table, Linked List, Design, Hash Function
 *
 * Algorithm:
 * Separate chaining HashSet over 1009 prime buckets storing keys in LinkedLists.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0705_DesignHashSet {
    private static final int CAP = 1009;
    private final List<List<Integer>> buckets = new ArrayList<>();

    public LC0705_DesignHashSet() {
        for (int i = 0; i < CAP; i++) buckets.add(new LinkedList<>());
    }

    public void add(int key) {
        List<Integer> b = buckets.get(key % CAP);
        if (!b.contains(key)) b.add(key);
    }

    public void remove(int key) {
        buckets.get(key % CAP).remove(Integer.valueOf(key));
    }

    public boolean contains(int key) {
        return buckets.get(key % CAP).contains(key);
    }

    public static void main(String[] args) {
        LC0705_DesignHashSet set = new LC0705_DesignHashSet();
        set.add(1); set.add(2); set.remove(2);
        System.out.println(set.contains(1) + "," + set.contains(2)); // true,false
    }
}
"""),
        ("LC0706_DesignHashMap.java", "LC0706 Design HashMap", """import java.util.*;

/**
 * Problem: 706. Design HashMap
 * Difficulty: Easy
 * Category: Array, Hash Table, Linked List, Design, Hash Function
 *
 * Algorithm:
 * Separate chaining HashMap using prime bucket array supporting O(1) expected put/get/remove.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0706_DesignHashMap {
    private static class Pair { int k, v; Pair(int k, int v){this.k=k;this.v=v;} }
    private static final int CAP = 1009;
    private final List<List<Pair>> buckets = new ArrayList<>();

    public LC0706_DesignHashMap() {
        for (int i = 0; i < CAP; i++) buckets.add(new LinkedList<>());
    }

    public void put(int key, int value) {
        List<Pair> b = buckets.get(key % CAP);
        for (Pair p : b) if (p.k == key) { p.v = value; return; }
        b.add(new Pair(key, value));
    }

    public int get(int key) {
        for (Pair p : buckets.get(key % CAP)) if (p.k == key) return p.v;
        return -1;
    }

    public void remove(int key) {
        buckets.get(key % CAP).removeIf(p -> p.k == key);
    }

    public static void main(String[] args) {
        LC0706_DesignHashMap map = new LC0706_DesignHashMap();
        map.put(1, 10);
        System.out.println(map.get(1)); // 10
    }
}
""")
    ],
    6: [
        ("LC0729_MyCalendarI.java", "LC0729 My Calendar I", """import java.util.*;

/**
 * Problem: 729. My Calendar I
 * Difficulty: Medium
 * Category: Binary Search, Design, Segment Tree, Ordered Set
 *
 * Algorithm:
 * Maintain non-overlapping events in TreeMap<start, end>; check floor and ceiling neighbors before inserting.
 *
 * Time Complexity: O(log N)
 * Space Complexity: O(N)
 */
public class LC0729_MyCalendarI {
    private final TreeMap<Integer, Integer> cal = new TreeMap<>();

    public boolean book(int start, int end) {
        Integer prev = cal.floorKey(start), next = cal.ceilingKey(start);
        if ((prev != null && cal.get(prev) > start) || (next != null && next < end)) return false;
        cal.put(start, end);
        return true;
    }

    public static void main(String[] args) {
        LC0729_MyCalendarI cal = new LC0729_MyCalendarI();
        System.out.println(cal.book(10, 20) + "," + cal.book(15, 25) + "," + cal.book(20, 30)); // true,false,true
    }
}
"""),
        ("LC0731_MyCalendarII.java", "LC0731 My Calendar II", """import java.util.*;

/**
 * Problem: 731. My Calendar II
 * Difficulty: Medium
 * Category: Array, Binary Search, Design, Segment Tree, Ordered Set
 *
 * Algorithm:
 * Sweep-line TreeMap delta counting (+1 at start, -1 at end); reject and rollback if active overlaps reach 3.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0731_MyCalendarII {
    private final TreeMap<Integer, Integer> delta = new TreeMap<>();

    public boolean book(int start, int end) {
        delta.merge(start, 1, Integer::sum);
        delta.merge(end, -1, Integer::sum);
        int active = 0;
        for (int v : delta.values()) {
            active += v;
            if (active >= 3) {
                delta.merge(start, -1, Integer::sum);
                delta.merge(end, 1, Integer::sum);
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0731_MyCalendarII cal = new LC0731_MyCalendarII();
        System.out.println(cal.book(10, 20) + "," + cal.book(50, 60) + "," + cal.book(10, 40) + "," + cal.book(5, 15));
    }
}
"""),
        ("LC0836_RectangleOverlap.java", "LC0836 Rectangle Overlap", """/**
 * Problem: 836. Rectangle Overlap
 * Difficulty: Easy
 * Category: Math, Geometry
 *
 * Algorithm:
 * Check strict X and Y interval overlaps Math.min(x2, x4) > Math.max(x1, x3) and same for Y.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(1)
 */
public class LC0836_RectangleOverlap {
    public boolean isRectangleOverlap(int[] rec1, int[] rec2) {
        return Math.min(rec1[2], rec2[2]) > Math.max(rec1[0], rec2[0]) &&
               Math.min(rec1[3], rec2[3]) > Math.max(rec1[1], rec2[1]);
    }

    public static void main(String[] args) {
        LC0836_RectangleOverlap sol = new LC0836_RectangleOverlap();
        System.out.println(sol.isRectangleOverlap(new int[]{0,0,2,2}, new int[]{1,1,3,3})); // true
    }
}
"""),
        ("LC0895_MaximumFrequencyStack.java", "LC0895 Maximum Frequency Stack", """import java.util.*;

/**
 * Problem: 895. Maximum Frequency Stack
 * Difficulty: Hard
 * Category: Hash Table, Stack, Design, Ordered Set
 *
 * Algorithm:
 * Maintain frequency map and frequency->stack map popping from maxFreq stack in strict O(1) time.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0895_MaximumFrequencyStack {
    private final Map<Integer, Integer> freq = new HashMap<>();
    private final Map<Integer, Deque<Integer>> group = new HashMap<>();
    private int maxFreq = 0;

    public void push(int val) {
        int f = freq.merge(val, 1, Integer::sum);
        maxFreq = Math.max(maxFreq, f);
        group.computeIfAbsent(f, k -> new ArrayDeque<>()).push(val);
    }

    public int pop() {
        int val = group.get(maxFreq).pop();
        freq.put(val, maxFreq - 1);
        if (group.get(maxFreq).isEmpty()) maxFreq--;
        return val;
    }

    public static void main(String[] args) {
        LC0895_MaximumFrequencyStack fs = new LC0895_MaximumFrequencyStack();
        fs.push(5); fs.push(7); fs.push(5);
        System.out.println(fs.pop()); // 5
    }
}
"""),
        ("LC0919_CompleteBinaryTreeInserter.java", "LC0919 Complete Binary Tree Inserter", """import java.util.*;

/**
 * Problem: 919. Complete Binary Tree Inserter
 * Difficulty: Medium
 * Category: Tree, Breadth-First Search, Design, Binary Tree
 *
 * Algorithm:
 * Seed BFS queue with nodes missing at least one child so insert attaches in O(1) time.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0919_CompleteBinaryTreeInserter {
    public static class TreeNode { int val; TreeNode left, right; TreeNode(int v){val=v;} }
    private final TreeNode root;
    private final Deque<TreeNode> incomplete = new ArrayDeque<>();

    public LC0919_CompleteBinaryTreeInserter(TreeNode root) {
        this.root = root;
        Queue<TreeNode> q = new LinkedList<>();
        q.offer(root);
        while (!q.isEmpty()) {
            TreeNode n = q.poll();
            if (n.left == null || n.right == null) incomplete.offerLast(n);
            if (n.left != null) q.offer(n.left);
            if (n.right != null) q.offer(n.right);
        }
    }

    public int insert(int val) {
        TreeNode parent = incomplete.peekFirst(), node = new TreeNode(val);
        incomplete.offerLast(node);
        if (parent.left == null) parent.left = node;
        else { parent.right = node; incomplete.pollFirst(); }
        return parent.val;
    }

    public TreeNode get_root() { return root; }

    public static void main(String[] args) {
        TreeNode r = new TreeNode(1);
        LC0919_CompleteBinaryTreeInserter ins = new LC0919_CompleteBinaryTreeInserter(r);
        System.out.println(ins.insert(2)); // 1
    }
}
"""),
        ("LC1146_SnapshotArray.java", "LC1146 Snapshot Array", """import java.util.*;

/**
 * Problem: 1146. Snapshot Array
 * Difficulty: Medium
 * Category: Array, Hash Table, Binary Search, Design
 *
 * Algorithm:
 * Per-index TreeMap storing snap_id -> value overrides; get queries floorEntry(snap_id) in O(log S).
 *
 * Time Complexity: O(log S)
 * Space Complexity: O(S)
 */
public class LC1146_SnapshotArray {
    private final List<TreeMap<Integer, Integer>> history = new ArrayList<>();
    private int snapId = 0;

    public LC1146_SnapshotArray(int length) {
        for (int i = 0; i < length; i++) {
            TreeMap<Integer, Integer> tm = new TreeMap<>();
            tm.put(0, 0);
            history.add(tm);
        }
    }

    public void set(int index, int val) { history.get(index).put(snapId, val); }
    public int snap() { return snapId++; }
    public int get(int index, int snap_id) { return history.get(index).floorEntry(snap_id).getValue(); }

    public static void main(String[] args) {
        LC1146_SnapshotArray sa = new LC1146_SnapshotArray(3);
        sa.set(0, 5);
        int s = sa.snap();
        sa.set(0, 6);
        System.out.println(sa.get(0, s)); // 5
    }
}
""")
    ],
    7: [
        ("LC1232_CheckStraightLine.java", "LC1232 Check If It Is a Straight Line", """/**
 * Problem: 1232. Check If It Is a Straight Line
 * Difficulty: Easy
 * Category: Array, Math, Geometry
 *
 * Algorithm:
 * Cross-product collinearity check avoiding division by zero: (y1 - y0)*(xi - x0) == (yi - y0)*(x1 - x0).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1232_CheckStraightLine {
    public boolean checkStraightLine(int[][] coordinates) {
        int x0 = coordinates[0][0], y0 = coordinates[0][1];
        int dx = coordinates[1][0] - x0, dy = coordinates[1][1] - y0;
        for (int i = 2; i < coordinates.length; i++) {
            if ((coordinates[i][1] - y0) * dx != dy * (coordinates[i][0] - x0)) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        LC1232_CheckStraightLine sol = new LC1232_CheckStraightLine();
        System.out.println(sol.checkStraightLine(new int[][]{{1,2},{2,3},{3,4},{4,5}})); // true
    }
}
"""),
        ("LC1260_Shift2DGrid.java", "LC1260 Shift 2D Grid", """import java.util.*;

/**
 * Problem: 1260. Shift 2D Grid
 * Difficulty: Easy
 * Category: Array, Matrix, Simulation
 *
 * Algorithm:
 * Flatten 2D indices modulo M * N translating index idx -> (idx + k) % (M * N) directly.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(M * N)
 */
public class LC1260_Shift2DGrid {
    public List<List<Integer>> shiftGrid(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length, total = m * n;
        int[][] out = new int[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int np = (r * n + c + k) % total;
                out[np / n][np % n] = grid[r][c];
            }
        }
        List<List<Integer>> res = new ArrayList<>();
        for (int[] row : out) {
            List<Integer> list = new ArrayList<>();
            for (int v : row) list.add(v);
            res.add(list);
        }
        return res;
    }

    public static void main(String[] args) {
        LC1260_Shift2DGrid sol = new LC1260_Shift2DGrid();
        System.out.println(sol.shiftGrid(new int[][]{{1,2,3},{4,5,6},{7,8,9}}, 1));
    }
}
"""),
        ("LC1352_ProductOfLastKNumbers.java", "LC1352 Product of the Last K Numbers", """import java.util.*;

/**
 * Problem: 1352. Product of the Last K Numbers
 * Difficulty: Medium
 * Category: Array, Math, Design, Data Stream, Prefix Sum
 *
 * Algorithm:
 * Maintain multiplicative prefix list resetting on zero so k-suffix queries run in O(1).
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC1352_ProductOfLastKNumbers {
    private final List<Integer> pref = new ArrayList<>();

    public LC1352_ProductOfLastKNumbers() { pref.add(1); }

    public void add(int num) {
        if (num == 0) { pref.clear(); pref.add(1); }
        else pref.add(pref.get(pref.size() - 1) * num);
    }

    public int getProduct(int k) {
        int n = pref.size();
        return k >= n ? 0 : pref.get(n - 1) / pref.get(n - 1 - k);
    }

    public static void main(String[] args) {
        LC1352_ProductOfLastKNumbers p = new LC1352_ProductOfLastKNumbers();
        p.add(3); p.add(0); p.add(2); p.add(5); p.add(4);
        System.out.println(p.getProduct(2)); // 20
    }
}
"""),
        ("LC1396_DesignUndergroundSystem.java", "LC1396 Design Underground System", """import java.util.*;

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
"""),
        ("LC1472_DesignBrowserHistory.java", "LC1472 Design Browser History", """import java.util.*;

/**
 * Problem: 1472. Design Browser History
 * Difficulty: Medium
 * Category: Array, Linked List, Stack, Design, Doubly-Linked List
 *
 * Algorithm:
 * Dynamic list with active index cursor and maxBound clearing forward history lazily on visit().
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC1472_DesignBrowserHistory {
    private final List<String> hist = new ArrayList<>();
    private int cur = 0, bound = 0;

    public LC1472_DesignBrowserHistory(String homepage) { hist.add(homepage); }

    public void visit(String url) {
        cur++;
        if (cur < hist.size()) hist.set(cur, url);
        else hist.add(url);
        bound = cur;
    }

    public String back(int steps) {
        cur = Math.max(0, cur - steps);
        return hist.get(cur);
    }

    public String forward(int steps) {
        cur = Math.min(bound, cur + steps);
        return hist.get(cur);
    }

    public static void main(String[] args) {
        LC1472_DesignBrowserHistory bh = new LC1472_DesignBrowserHistory("leetcode.com");
        bh.visit("google.com"); bh.visit("github.com");
        System.out.println(bh.back(1)); // google.com
    }
}
"""),
        ("LC1603_DesignParkingSystem.java", "LC1603 Design Parking System", """/**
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
""")
    ]
}

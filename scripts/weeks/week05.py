WEEK_NUM = 5
WEEK_THEME = "Arrays, Matrix & Two Pointers"

DAYS = {
    1: [
        ("LC0031_NextPermutation.java", "LC0031 Next Permutation", """import java.util.*;

/**
 * Problem: 31. Next Permutation
 * Difficulty: Medium
 * Category: Array, Two Pointers
 *
 * Algorithm:
 * Scan right-to-left to locate the first decreasing pivot nums[i] < nums[i+1].
 * Swap with the smallest larger suffix element, then reverse the suffix.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0031_NextPermutation {
    public void nextPermutation(int[] nums) {
        int i = nums.length - 2;
        while (i >= 0 && nums[i] >= nums[i + 1]) i--;
        if (i >= 0) {
            int j = nums.length - 1;
            while (nums[j] <= nums[i]) j--;
            swap(nums, i, j);
        }
        reverse(nums, i + 1, nums.length - 1);
    }

    private void swap(int[] a, int i, int j) {
        int t = a[i]; a[i] = a[j]; a[j] = t;
    }

    private void reverse(int[] a, int l, int r) {
        while (l < r) swap(a, l++, r--);
    }

    public static void main(String[] args) {
        LC0031_NextPermutation sol = new LC0031_NextPermutation();
        int[] a = {1, 2, 3};
        sol.nextPermutation(a);
        System.out.println(Arrays.toString(a));
    }
}
"""),
        ("LC0041_FirstMissingPositive.java", "LC0041 First Missing Positive", """/**
 * Problem: 41. First Missing Positive
 * Difficulty: Hard
 * Category: Array, Hash Table
 *
 * Algorithm:
 * Cyclic sort placing each positive x in [1, n] at index x - 1.
 * First index i with nums[i] != i + 1 reveals the missing integer.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0041_FirstMissingPositive {
    public int firstMissingPositive(int[] nums) {
        int n = nums.length;
        for (int i = 0; i < n; i++) {
            while (nums[i] > 0 && nums[i] <= n && nums[nums[i] - 1] != nums[i]) {
                int target = nums[i] - 1;
                int tmp = nums[target];
                nums[target] = nums[i];
                nums[i] = tmp;
            }
        }
        for (int i = 0; i < n; i++) {
            if (nums[i] != i + 1) return i + 1;
        }
        return n + 1;
    }

    public static void main(String[] args) {
        LC0041_FirstMissingPositive sol = new LC0041_FirstMissingPositive();
        System.out.println(sol.firstMissingPositive(new int[]{3, 4, -1, 1})); // 2
    }
}
"""),
        ("LC0059_SpiralMatrixII.java", "LC0059 Spiral Matrix II", """import java.util.*;

/**
 * Problem: 59. Spiral Matrix II
 * Difficulty: Medium
 * Category: Array, Matrix, Simulation
 *
 * Algorithm:
 * Layer-by-layer boundary traversal filling values 1..n^2 clockwise.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(1)
 */
public class LC0059_SpiralMatrixII {
    public int[][] generateMatrix(int n) {
        int[][] m = new int[n][n];
        int top = 0, bottom = n - 1, left = 0, right = n - 1, val = 1;
        while (top <= bottom && left <= right) {
            for (int c = left; c <= right; c++) m[top][c] = val++;
            top++;
            for (int r = top; r <= bottom; r++) m[r][right] = val++;
            right--;
            if (top <= bottom) {
                for (int c = right; c >= left; c--) m[bottom][c] = val++;
                bottom--;
            }
            if (left <= right) {
                for (int r = bottom; r >= top; r--) m[r][left] = val++;
                left++;
            }
        }
        return m;
    }

    public static void main(String[] args) {
        LC0059_SpiralMatrixII sol = new LC0059_SpiralMatrixII();
        System.out.println(Arrays.deepToString(sol.generateMatrix(3)));
    }
}
"""),
        ("LC0060_PermutationSequence.java", "LC0060 Permutation Sequence", """import java.util.*;

/**
 * Problem: 60. Permutation Sequence
 * Difficulty: Hard
 * Category: Math, Recursion
 *
 * Algorithm:
 * Factorial number system picks each digit directly by dividing (k - 1) by (n - 1)!.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N)
 */
public class LC0060_PermutationSequence {
    public String getPermutation(int n, int k) {
        List<Integer> nums = new ArrayList<>();
        int fact = 1;
        for (int i = 1; i <= n; i++) {
            nums.add(i);
            fact *= i;
        }
        k--;
        StringBuilder sb = new StringBuilder();
        for (int i = n; i >= 1; i--) {
            fact /= i;
            int idx = k / fact;
            sb.append(nums.remove(idx));
            k %= fact;
        }
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0060_PermutationSequence sol = new LC0060_PermutationSequence();
        System.out.println(sol.getPermutation(3, 3)); // 213
    }
}
"""),
        ("LC0118_PascalsTriangle.java", "LC0118 Pascal's Triangle", """import java.util.*;

/**
 * Problem: 118. Pascal's Triangle
 * Difficulty: Easy
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Build row by row where interior entry equals sum of two elements directly above.
 *
 * Time Complexity: O(N^2)
 * Space Complexity: O(N^2)
 */
public class LC0118_PascalsTriangle {
    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> tri = new ArrayList<>();
        for (int r = 0; r < numRows; r++) {
            List<Integer> row = new ArrayList<>();
            for (int c = 0; c <= r; c++) {
                if (c == 0 || c == r) row.add(1);
                else row.add(tri.get(r - 1).get(c - 1) + tri.get(r - 1).get(c));
            }
            tri.add(row);
        }
        return tri;
    }

    public static void main(String[] args) {
        LC0118_PascalsTriangle sol = new LC0118_PascalsTriangle();
        System.out.println(sol.generate(5));
    }
}
"""),
        ("LC0119_PascalsTriangleII.java", "LC0119 Pascal's Triangle II", """import java.util.*;

/**
 * Problem: 119. Pascal's Triangle II
 * Difficulty: Easy
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Update single row list in-place backward from right to left to avoid overwriting prior terms.
 *
 * Time Complexity: O(K^2)
 * Space Complexity: O(K)
 */
public class LC0119_PascalsTriangleII {
    public List<Integer> getRow(int rowIndex) {
        List<Integer> row = new ArrayList<>();
        row.add(1);
        for (int r = 1; r <= rowIndex; r++) {
            for (int c = r - 1; c >= 1; c--) {
                row.set(c, row.get(c) + row.get(c - 1));
            }
            row.add(1);
        }
        return row;
    }

    public static void main(String[] args) {
        LC0119_PascalsTriangleII sol = new LC0119_PascalsTriangleII();
        System.out.println(sol.getRow(4)); // [1, 4, 6, 4, 1]
    }
}
""")
    ],
    2: [
        ("LC0122_BestTimeToBuyAndSellStockII.java", "LC0122 Best Time to Buy and Sell Stock II", """/**
 * Problem: 122. Best Time to Buy and Sell Stock II
 * Difficulty: Medium
 * Category: Array, Dynamic Programming, Greedy
 *
 * Algorithm:
 * Sum every positive consecutive day-to-day price gain greedily.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0122_BestTimeToBuyAndSellStockII {
    public int maxProfit(int[] prices) {
        int profit = 0;
        for (int i = 1; i < prices.length; i++) {
            if (prices[i] > prices[i - 1]) profit += prices[i] - prices[i - 1];
        }
        return profit;
    }

    public static void main(String[] args) {
        LC0122_BestTimeToBuyAndSellStockII sol = new LC0122_BestTimeToBuyAndSellStockII();
        System.out.println(sol.maxProfit(new int[]{7, 1, 5, 3, 6, 4})); // 7
    }
}
"""),
        ("LC0123_BestTimeToBuyAndSellStockIII.java", "LC0123 Best Time to Buy and Sell Stock III", """/**
 * Problem: 123. Best Time to Buy and Sell Stock III
 * Difficulty: Hard
 * Category: Array, Dynamic Programming
 *
 * Algorithm:
 * Four-state rolling DP tracking best balances after buy1, sell1, buy2, and sell2.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0123_BestTimeToBuyAndSellStockIII {
    public int maxProfit(int[] prices) {
        int buy1 = Integer.MIN_VALUE, sell1 = 0;
        int buy2 = Integer.MIN_VALUE, sell2 = 0;
        for (int p : prices) {
            buy1 = Math.max(buy1, -p);
            sell1 = Math.max(sell1, buy1 + p);
            buy2 = Math.max(buy2, sell1 - p);
            sell2 = Math.max(sell2, buy2 + p);
        }
        return sell2;
    }

    public static void main(String[] args) {
        LC0123_BestTimeToBuyAndSellStockIII sol = new LC0123_BestTimeToBuyAndSellStockIII();
        System.out.println(sol.maxProfit(new int[]{3, 3, 5, 0, 0, 3, 1, 4})); // 6
    }
}
"""),
        ("LC0135_Candy.java", "LC0135 Candy", """import java.util.*;

/**
 * Problem: 135. Candy
 * Difficulty: Hard
 * Category: Array, Greedy
 *
 * Algorithm:
 * Two greedy passes: left-to-right raises candies on rising ratings, right-to-left reconciles falling neighbors.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0135_Candy {
    public int candy(int[] ratings) {
        int n = ratings.length;
        int[] c = new int[n];
        Arrays.fill(c, 1);
        for (int i = 1; i < n; i++) {
            if (ratings[i] > ratings[i - 1]) c[i] = c[i - 1] + 1;
        }
        for (int i = n - 2; i >= 0; i--) {
            if (ratings[i] > ratings[i + 1]) c[i] = Math.max(c[i], c[i + 1] + 1);
        }
        int total = 0;
        for (int x : c) total += x;
        return total;
    }

    public static void main(String[] args) {
        LC0135_Candy sol = new LC0135_Candy();
        System.out.println(sol.candy(new int[]{1, 0, 2})); // 5
    }
}
"""),
        ("LC0136_SingleNumber.java", "LC0136 Single Number", """/**
 * Problem: 136. Single Number
 * Difficulty: Easy
 * Category: Array, Bit Manipulation
 *
 * Algorithm:
 * XOR cancels every paired integer leaving only the unpaired element.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0136_SingleNumber {
    public int singleNumber(int[] nums) {
        int ans = 0;
        for (int x : nums) ans ^= x;
        return ans;
    }

    public static void main(String[] args) {
        LC0136_SingleNumber sol = new LC0136_SingleNumber();
        System.out.println(sol.singleNumber(new int[]{4, 1, 2, 1, 2})); // 4
    }
}
"""),
        ("LC0137_SingleNumberII.java", "LC0137 Single Number II", """/**
 * Problem: 137. Single Number II
 * Difficulty: Medium
 * Category: Array, Bit Manipulation
 *
 * Algorithm:
 * Count modulo-3 occurrences for each bit across 32 positions using two bitmask accumulators.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0137_SingleNumberII {
    public int singleNumber(int[] nums) {
        int ones = 0, twos = 0;
        for (int x : nums) {
            ones = (ones ^ x) & ~twos;
            twos = (twos ^ x) & ~ones;
        }
        return ones;
    }

    public static void main(String[] args) {
        LC0137_SingleNumberII sol = new LC0137_SingleNumberII();
        System.out.println(sol.singleNumber(new int[]{2, 2, 3, 2})); // 3
    }
}
"""),
        ("LC0169_MajorityElement.java", "LC0169 Majority Element", """/**
 * Problem: 169. Majority Element
 * Difficulty: Easy
 * Category: Array, Hash Table, Counting, Sorting
 *
 * Algorithm:
 * Boyer-Moore Majority Vote maintaining candidate and net vote balance in O(1) space.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0169_MajorityElement {
    public int majorityElement(int[] nums) {
        int cand = 0, votes = 0;
        for (int x : nums) {
            if (votes == 0) cand = x;
            votes += (x == cand) ? 1 : -1;
        }
        return cand;
    }

    public static void main(String[] args) {
        LC0169_MajorityElement sol = new LC0169_MajorityElement();
        System.out.println(sol.majorityElement(new int[]{2, 2, 1, 1, 1, 2, 2})); // 2
    }
}
""")
    ],
    3: [
        ("LC0179_LargestNumber.java", "LC0179 Largest Number", """import java.util.*;

/**
 * Problem: 179. Largest Number
 * Difficulty: Medium
 * Category: Array, String, Greedy, Sorting
 *
 * Algorithm:
 * Sort stringified numbers using concatenation comparator (b + a).compareTo(a + b).
 *
 * Time Complexity: O(N log N)
 * Space Complexity: O(N)
 */
public class LC0179_LargestNumber {
    public String largestNumber(int[] nums) {
        String[] s = new String[nums.length];
        for (int i = 0; i < nums.length; i++) s[i] = String.valueOf(nums[i]);
        Arrays.sort(s, (a, b) -> (b + a).compareTo(a + b));
        if (s[0].equals("0")) return "0";
        StringBuilder sb = new StringBuilder();
        for (String p : s) sb.append(p);
        return sb.toString();
    }

    public static void main(String[] args) {
        LC0179_LargestNumber sol = new LC0179_LargestNumber();
        System.out.println(sol.largestNumber(new int[]{3, 30, 34, 5, 9})); // 9534330
    }
}
"""),
        ("LC0217_ContainsDuplicate.java", "LC0217 Contains Duplicate", """import java.util.*;

/**
 * Problem: 217. Contains Duplicate
 * Difficulty: Easy
 * Category: Array, Hash Table, Sorting
 *
 * Algorithm:
 * Insert elements into a HashSet; return true immediately if add() returns false.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0217_ContainsDuplicate {
    public boolean containsDuplicate(int[] nums) {
        Set<Integer> seen = new HashSet<>();
        for (int n : nums) {
            if (!seen.add(n)) return true;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0217_ContainsDuplicate sol = new LC0217_ContainsDuplicate();
        System.out.println(sol.containsDuplicate(new int[]{1, 2, 3, 1})); // true
    }
}
"""),
        ("LC0219_ContainsDuplicateII.java", "LC0219 Contains Duplicate II", """import java.util.*;

/**
 * Problem: 219. Contains Duplicate II
 * Difficulty: Easy
 * Category: Array, Hash Table, Sliding Window
 *
 * Algorithm:
 * Maintain sliding HashSet of at most k recent numbers; duplicate insertion within window confirms distance <= k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(K)
 */
public class LC0219_ContainsDuplicateII {
    public boolean containsNearbyDuplicate(int[] nums, int k) {
        Set<Integer> win = new HashSet<>();
        for (int i = 0; i < nums.length; i++) {
            if (i > k) win.remove(nums[i - k - 1]);
            if (!win.add(nums[i])) return true;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0219_ContainsDuplicateII sol = new LC0219_ContainsDuplicateII();
        System.out.println(sol.containsNearbyDuplicate(new int[]{1, 2, 3, 1}, 3)); // true
    }
}
"""),
        ("LC0228_SummaryRanges.java", "LC0228 Summary Ranges", """import java.util.*;

/**
 * Problem: 228. Summary Ranges
 * Difficulty: Easy
 * Category: Array
 *
 * Algorithm:
 * Group contiguous runs where nums[i+1] == nums[i] + 1 and format as single value or "start->end".
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0228_SummaryRanges {
    public List<String> summaryRanges(int[] nums) {
        List<String> res = new ArrayList<>();
        int i = 0;
        while (i < nums.length) {
            int start = nums[i];
            while (i + 1 < nums.length && nums[i + 1] == nums[i] + 1) i++;
            res.add(start == nums[i] ? String.valueOf(start) : start + "->" + nums[i]);
            i++;
        }
        return res;
    }

    public static void main(String[] args) {
        LC0228_SummaryRanges sol = new LC0228_SummaryRanges();
        System.out.println(sol.summaryRanges(new int[]{0, 1, 2, 4, 5, 7}));
    }
}
"""),
        ("LC0229_MajorityElementII.java", "LC0229 Majority Element II", """import java.util.*;

/**
 * Problem: 229. Majority Element II
 * Difficulty: Medium
 * Category: Array, Hash Table, Counting
 *
 * Algorithm:
 * Generalized Boyer-Moore voting for two candidates appearing strictly more than N/3 times, followed by count verification.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0229_MajorityElementII {
    public List<Integer> majorityElement(int[] nums) {
        int c1 = 0, c2 = 1, v1 = 0, v2 = 0;
        for (int n : nums) {
            if (n == c1) v1++;
            else if (n == c2) v2++;
            else if (v1 == 0) { c1 = n; v1 = 1; }
            else if (v2 == 0) { c2 = n; v2 = 1; }
            else { v1--; v2--; }
        }
        v1 = 0; v2 = 0;
        for (int n : nums) {
            if (n == c1) v1++;
            else if (n == c2) v2++;
        }
        List<Integer> res = new ArrayList<>();
        if (v1 > nums.length / 3) res.add(c1);
        if (v2 > nums.length / 3) res.add(c2);
        return res;
    }

    public static void main(String[] args) {
        LC0229_MajorityElementII sol = new LC0229_MajorityElementII();
        System.out.println(sol.majorityElement(new int[]{3, 2, 3})); // [3]
    }
}
"""),
        ("LC0274_HIndex.java", "LC0274 H-Index", """/**
 * Problem: 274. H-Index
 * Difficulty: Medium
 * Category: Array, Sorting, Counting Sort
 *
 * Algorithm:
 * Bucket sort citations clamped at n; accumulate counts downward until total >= h.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0274_HIndex {
    public int hIndex(int[] citations) {
        int n = citations.length;
        int[] buckets = new int[n + 1];
        for (int c : citations) buckets[Math.min(c, n)]++;
        int count = 0;
        for (int h = n; h >= 0; h--) {
            count += buckets[h];
            if (count >= h) return h;
        }
        return 0;
    }

    public static void main(String[] args) {
        LC0274_HIndex sol = new LC0274_HIndex();
        System.out.println(sol.hIndex(new int[]{3, 0, 6, 1, 5})); // 3
    }
}
""")
    ],
    4: [
        ("LC0287_FindTheDuplicateNumber.java", "LC0287 Find the Duplicate Number", """/**
 * Problem: 287. Find the Duplicate Number
 * Difficulty: Medium
 * Category: Array, Two Pointers, Binary Search, Bit Manipulation
 *
 * Algorithm:
 * Floyd's Tortoise and Hare cycle detection viewing values as next-index pointers.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0287_FindTheDuplicateNumber {
    public int findDuplicate(int[] nums) {
        int slow = nums[0], fast = nums[0];
        do {
            slow = nums[slow];
            fast = nums[nums[fast]];
        } while (slow != fast);
        slow = nums[0];
        while (slow != fast) {
            slow = nums[slow];
            fast = nums[fast];
        }
        return slow;
    }

    public static void main(String[] args) {
        LC0287_FindTheDuplicateNumber sol = new LC0287_FindTheDuplicateNumber();
        System.out.println(sol.findDuplicate(new int[]{1, 3, 4, 2, 2})); // 2
    }
}
"""),
        ("LC0289_GameOfLife.java", "LC0289 Game of Life", """import java.util.*;

/**
 * Problem: 289. Game of Life
 * Difficulty: Medium
 * Category: Array, Matrix, Simulation
 *
 * Algorithm:
 * Encode next state in bit 1 while preserving original state in bit 0, then right-shift every cell by 1.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(1)
 */
public class LC0289_GameOfLife {
    public void gameOfLife(int[][] board) {
        int m = board.length, n = board[0].length;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int live = countNeighbors(board, r, c, m, n);
                if ((board[r][c] & 1) == 1 && (live == 2 || live == 3)) board[r][c] |= 2;
                else if ((board[r][c] & 1) == 0 && live == 3) board[r][c] |= 2;
            }
        }
        for (int r = 0; r < m; r++)
            for (int c = 0; c < n; c++) board[r][c] >>= 1;
    }

    private int countNeighbors(int[][] b, int r, int c, int m, int n) {
        int cnt = 0;
        for (int dr = -1; dr <= 1; dr++) {
            for (int dc = -1; dc <= 1; dc++) {
                if (dr == 0 && dc == 0) continue;
                int nr = r + dr, nc = c + dc;
                if (nr >= 0 && nr < m && nc >= 0 && nc < n) cnt += b[nr][nc] & 1;
            }
        }
        return cnt;
    }

    public static void main(String[] args) {
        LC0289_GameOfLife sol = new LC0289_GameOfLife();
        int[][] b = {{0,1,0},{0,0,1},{1,1,1},{0,0,0}};
        sol.gameOfLife(b);
        System.out.println(Arrays.deepToString(b));
    }
}
"""),
        ("LC0303_RangeSumQueryImmutable.java", "LC0303 Range Sum Query - Immutable", """/**
 * Problem: 303. Range Sum Query - Immutable
 * Difficulty: Easy
 * Category: Array, Design, Prefix Sum
 *
 * Algorithm:
 * Precompute 1D prefix sums allowing O(1) subarray sum queries.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(N)
 */
public class LC0303_RangeSumQueryImmutable {
    private final int[] prefix;

    public LC0303_RangeSumQueryImmutable(int[] nums) {
        prefix = new int[nums.length + 1];
        for (int i = 0; i < nums.length; i++) prefix[i + 1] = prefix[i] + nums[i];
    }

    public int sumRange(int left, int right) {
        return prefix[right + 1] - prefix[left];
    }

    public static void main(String[] args) {
        LC0303_RangeSumQueryImmutable numArray = new LC0303_RangeSumQueryImmutable(new int[]{-2, 0, 3, -5, 2, -1});
        System.out.println(numArray.sumRange(0, 2)); // 1
        System.out.println(numArray.sumRange(2, 5)); // -1
    }
}
"""),
        ("LC0304_RangeSumQuery2D.java", "LC0304 Range Sum Query 2D - Immutable", """/**
 * Problem: 304. Range Sum Query 2D - Immutable
 * Difficulty: Medium
 * Category: Array, Design, Matrix, Prefix Sum
 *
 * Algorithm:
 * 2D inclusion-exclusion prefix sum table for constant-time rectangular region queries.
 *
 * Time Complexity: O(1)
 * Space Complexity: O(M * N)
 */
public class LC0304_RangeSumQuery2D {
    private final int[][] pref;

    public LC0304_RangeSumQuery2D(int[][] matrix) {
        int m = matrix.length, n = matrix[0].length;
        pref = new int[m + 1][n + 1];
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                pref[r][c] = matrix[r - 1][c - 1] + pref[r - 1][c] + pref[r][c - 1] - pref[r - 1][c - 1];
            }
        }
    }

    public int sumRegion(int r1, int c1, int r2, int c2) {
        return pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1];
    }

    public static void main(String[] args) {
        LC0304_RangeSumQuery2D q = new LC0304_RangeSumQuery2D(new int[][]{{3,0,1},{5,6,3},{1,2,0}});
        System.out.println(q.sumRegion(1, 1, 2, 2)); // 11
    }
}
"""),
        ("LC0334_IncreasingTripletSubsequence.java", "LC0334 Increasing Triplet Subsequence", """/**
 * Problem: 334. Increasing Triplet Subsequence
 * Difficulty: Medium
 * Category: Array, Greedy
 *
 * Algorithm:
 * Track smallest first value and smallest second value; any element strictly above second confirms triplet.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0334_IncreasingTripletSubsequence {
    public boolean increasingTriplet(int[] nums) {
        int first = Integer.MAX_VALUE, second = Integer.MAX_VALUE;
        for (int n : nums) {
            if (n <= first) first = n;
            else if (n <= second) second = n;
            else return true;
        }
        return false;
    }

    public static void main(String[] args) {
        LC0334_IncreasingTripletSubsequence sol = new LC0334_IncreasingTripletSubsequence();
        System.out.println(sol.increasingTriplet(new int[]{2, 1, 5, 0, 4, 6})); // true
    }
}
"""),
        ("LC0349_IntersectionOfTwoArrays.java", "LC0349 Intersection of Two Arrays", """import java.util.*;

/**
 * Problem: 349. Intersection of Two Arrays
 * Difficulty: Easy
 * Category: Array, Hash Table, Two Pointers, Binary Search
 *
 * Algorithm:
 * HashSet deduplication filtering common elements across both input arrays.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N)
 */
public class LC0349_IntersectionOfTwoArrays {
    public int[] intersection(int[] nums1, int[] nums2) {
        Set<Integer> s1 = new HashSet<>();
        for (int n : nums1) s1.add(n);
        Set<Integer> res = new HashSet<>();
        for (int n : nums2) if (s1.contains(n)) res.add(n);
        int[] out = new int[res.size()];
        int i = 0;
        for (int n : res) out[i++] = n;
        return out;
    }

    public static void main(String[] args) {
        LC0349_IntersectionOfTwoArrays sol = new LC0349_IntersectionOfTwoArrays();
        System.out.println(Arrays.toString(sol.intersection(new int[]{1,2,2,1}, new int[]{2,2}))); // [2]
    }
}
""")
    ],
    5: [
        ("LC0350_IntersectionOfTwoArraysII.java", "LC0350 Intersection of Two Arrays II", """import java.util.*;

/**
 * Problem: 350. Intersection of Two Arrays II
 * Difficulty: Easy
 * Category: Array, Hash Table, Two Pointers, Sorting
 *
 * Algorithm:
 * Frequency HashMap counts occurrences in nums1 and matches decrements from nums2.
 *
 * Time Complexity: O(N + M)
 * Space Complexity: O(N)
 */
public class LC0350_IntersectionOfTwoArraysII {
    public int[] intersect(int[] nums1, int[] nums2) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int n : nums1) freq.merge(n, 1, Integer::sum);
        List<Integer> list = new ArrayList<>();
        for (int n : nums2) {
            if (freq.getOrDefault(n, 0) > 0) {
                list.add(n);
                freq.put(n, freq.get(n) - 1);
            }
        }
        return list.stream().mapToInt(Integer::intValue).toArray();
    }

    public static void main(String[] args) {
        LC0350_IntersectionOfTwoArraysII sol = new LC0350_IntersectionOfTwoArraysII();
        System.out.println(Arrays.toString(sol.intersect(new int[]{4,9,5}, new int[]{9,4,9,8,4})));
    }
}
"""),
        ("LC0384_ShuffleAnArray.java", "LC0384 Shuffle an Array", """import java.util.*;

/**
 * Problem: 384. Shuffle an Array
 * Difficulty: Medium
 * Category: Array, Math, Randomized
 *
 * Algorithm:
 * Fisher-Yates uniform in-place shuffle swapping each index i with random index j in [i, n-1].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0384_ShuffleAnArray {
    private final int[] original;
    private final int[] cur;
    private final Random rand = new Random();

    public LC0384_ShuffleAnArray(int[] nums) {
        original = nums.clone();
        cur = nums.clone();
    }

    public int[] reset() {
        System.arraycopy(original, 0, cur, 0, original.length);
        return cur;
    }

    public int[] shuffle() {
        for (int i = 0; i < cur.length; i++) {
            int j = i + rand.nextInt(cur.length - i);
            int tmp = cur[i]; cur[i] = cur[j]; cur[j] = tmp;
        }
        return cur;
    }

    public static void main(String[] args) {
        LC0384_ShuffleAnArray s = new LC0384_ShuffleAnArray(new int[]{1, 2, 3});
        System.out.println(Arrays.toString(s.shuffle()));
        System.out.println(Arrays.toString(s.reset()));
    }
}
"""),
        ("LC0442_FindAllDuplicates.java", "LC0442 Find All Duplicates in an Array", """import java.util.*;

/**
 * Problem: 442. Find All Duplicates in an Array
 * Difficulty: Medium
 * Category: Array, Hash Table
 *
 * Algorithm:
 * In-place sign negation marking: seeing a negative entry at index abs(x)-1 indicates duplicate x.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0442_FindAllDuplicates {
    public List<Integer> findDuplicates(int[] nums) {
        List<Integer> res = new ArrayList<>();
        for (int n : nums) {
            int idx = Math.abs(n) - 1;
            if (nums[idx] < 0) res.add(idx + 1);
            nums[idx] = -nums[idx];
        }
        return res;
    }

    public static void main(String[] args) {
        LC0442_FindAllDuplicates sol = new LC0442_FindAllDuplicates();
        System.out.println(sol.findDuplicates(new int[]{4,3,2,7,8,2,3,1})); // [2, 3]
    }
}
"""),
        ("LC0448_FindDisappearedNumbers.java", "LC0448 Find All Numbers Disappeared in an Array", """import java.util.*;

/**
 * Problem: 448. Find All Numbers Disappeared in an Array
 * Difficulty: Easy
 * Category: Array, Hash Table
 *
 * Algorithm:
 * Mark visited indices negative using values in 1..n; remaining positive indices identify missing numbers.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0448_FindDisappearedNumbers {
    public List<Integer> findDisappearedNumbers(int[] nums) {
        for (int n : nums) {
            int idx = Math.abs(n) - 1;
            if (nums[idx] > 0) nums[idx] = -nums[idx];
        }
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] > 0) res.add(i + 1);
        }
        return res;
    }

    public static void main(String[] args) {
        LC0448_FindDisappearedNumbers sol = new LC0448_FindDisappearedNumbers();
        System.out.println(sol.findDisappearedNumbers(new int[]{4,3,2,7,8,2,3,1})); // [5, 6]
    }
}
"""),
        ("LC0485_MaxConsecutiveOnes.java", "LC0485 Max Consecutive Ones", """/**
 * Problem: 485. Max Consecutive Ones
 * Difficulty: Easy
 * Category: Array
 *
 * Algorithm:
 * Single pass tracking current streak of 1s and updating maximum streak.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0485_MaxConsecutiveOnes {
    public int findMaxConsecutiveOnes(int[] nums) {
        int cur = 0, best = 0;
        for (int x : nums) {
            cur = (x == 1) ? cur + 1 : 0;
            best = Math.max(best, cur);
        }
        return best;
    }

    public static void main(String[] args) {
        LC0485_MaxConsecutiveOnes sol = new LC0485_MaxConsecutiveOnes();
        System.out.println(sol.findMaxConsecutiveOnes(new int[]{1,1,0,1,1,1})); // 3
    }
}
"""),
        ("LC0523_ContinuousSubarraySum.java", "LC0523 Continuous Subarray Sum", """import java.util.*;

/**
 * Problem: 523. Continuous Subarray Sum
 * Difficulty: Medium
 * Category: Array, Hash Table, Math, Prefix Sum
 *
 * Algorithm:
 * Store earliest index seen for each prefix sum modulo k; matching remainders separated by >= 2 sum to a multiple of k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(K)
 */
public class LC0523_ContinuousSubarraySum {
    public boolean checkSubarraySum(int[] nums, int k) {
        Map<Integer, Integer> seen = new HashMap<>();
        seen.put(0, -1);
        int rem = 0;
        for (int i = 0; i < nums.length; i++) {
            rem = (rem + nums[i]) % k;
            if (seen.containsKey(rem)) {
                if (i - seen.get(rem) >= 2) return true;
            } else {
                seen.put(rem, i);
            }
        }
        return false;
    }

    public static void main(String[] args) {
        LC0523_ContinuousSubarraySum sol = new LC0523_ContinuousSubarraySum();
        System.out.println(sol.checkSubarraySum(new int[]{23, 2, 4, 6, 7}, 6)); // true
    }
}
""")
    ],
    6: [
        ("LC0532_KDiffPairsInArray.java", "LC0532 K-diff Pairs in an Array", """import java.util.*;

/**
 * Problem: 532. K-diff Pairs in an Array
 * Difficulty: Medium
 * Category: Array, Hash Table, Two Pointers, Sorting
 *
 * Algorithm:
 * Frequency map checks if n + k exists (or frequency >= 2 when k == 0).
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0532_KDiffPairsInArray {
    public int findPairs(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int n : nums) freq.merge(n, 1, Integer::sum);
        int count = 0;
        for (int key : freq.keySet()) {
            if (k == 0) {
                if (freq.get(key) >= 2) count++;
            } else if (freq.containsKey(key + k)) {
                count++;
            }
        }
        return count;
    }

    public static void main(String[] args) {
        LC0532_KDiffPairsInArray sol = new LC0532_KDiffPairsInArray();
        System.out.println(sol.findPairs(new int[]{3, 1, 4, 1, 5}, 2)); // 2
    }
}
"""),
        ("LC0566_ReshapeTheMatrix.java", "LC0566 Reshape the Matrix", """import java.util.*;

/**
 * Problem: 566. Reshape the Matrix
 * Difficulty: Easy
 * Category: Array, Matrix, Simulation
 *
 * Algorithm:
 * Linear index mapping idx -> (idx / cols, idx % cols) across source and target dimensions.
 *
 * Time Complexity: O(M * N)
 * Space Complexity: O(1)
 */
public class LC0566_ReshapeTheMatrix {
    public int[][] matrixReshape(int[][] mat, int r, int c) {
        int m = mat.length, n = mat[0].length;
        if (m * n != r * c) return mat;
        int[][] out = new int[r][c];
        for (int i = 0; i < m * n; i++) {
            out[i / c][i % c] = mat[i / n][i % n];
        }
        return out;
    }

    public static void main(String[] args) {
        LC0566_ReshapeTheMatrix sol = new LC0566_ReshapeTheMatrix();
        System.out.println(Arrays.deepToString(sol.matrixReshape(new int[][]{{1,2},{3,4}}, 1, 4)));
    }
}
"""),
        ("LC0581_ShortestUnsortedSubarray.java", "LC0581 Shortest Unsorted Continuous Subarray", """/**
 * Problem: 581. Shortest Unsorted Continuous Subarray
 * Difficulty: Medium
 * Category: Array, Two Pointers, Stack, Greedy, Sorting
 *
 * Algorithm:
 * Sweep left-to-right tracking running max to find rightmost out-of-order index, and right-to-left for leftmost.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0581_ShortestUnsortedSubarray {
    public int findUnsortedSubarray(int[] nums) {
        int n = nums.length, maxSeen = Integer.MIN_VALUE, minSeen = Integer.MAX_VALUE;
        int right = -1, left = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] < maxSeen) right = i;
            else maxSeen = nums[i];
        }
        for (int i = n - 1; i >= 0; i--) {
            if (nums[i] > minSeen) left = i;
            else minSeen = nums[i];
        }
        return right == -1 ? 0 : right - left + 1;
    }

    public static void main(String[] args) {
        LC0581_ShortestUnsortedSubarray sol = new LC0581_ShortestUnsortedSubarray();
        System.out.println(sol.findUnsortedSubarray(new int[]{2,6,4,8,10,9,15})); // 5
    }
}
"""),
        ("LC0605_CanPlaceFlowers.java", "LC0605 Can Place Flowers", """/**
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
"""),
        ("LC0665_NonDecreasingArray.java", "LC0665 Non-decreasing Array", """/**
 * Problem: 665. Non-decreasing Array
 * Difficulty: Medium
 * Category: Array
 *
 * Algorithm:
 * Allow at most one modification: lower nums[i-1] when safe (nums[i-2] <= nums[i]), otherwise raise nums[i].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0665_NonDecreasingArray {
    public boolean checkPossibility(int[] nums) {
        int mods = 0;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] < nums[i - 1]) {
                if (++mods > 1) return false;
                if (i >= 2 && nums[i] < nums[i - 2]) nums[i] = nums[i - 1];
                else nums[i - 1] = nums[i];
            }
        }
        return true;
    }

    public static void main(String[] args) {
        LC0665_NonDecreasingArray sol = new LC0665_NonDecreasingArray();
        System.out.println(sol.checkPossibility(new int[]{4, 2, 3})); // true
    }
}
"""),
        ("LC0724_FindPivotIndex.java", "LC0724 Find Pivot Index", """/**
 * Problem: 724. Find Pivot Index
 * Difficulty: Easy
 * Category: Array, Prefix Sum
 *
 * Algorithm:
 * Compute total sum, then scan maintaining left sum; pivot exists where left == total - left - nums[i].
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0724_FindPivotIndex {
    public int pivotIndex(int[] nums) {
        int total = 0;
        for (int n : nums) total += n;
        int left = 0;
        for (int i = 0; i < nums.length; i++) {
            if (left == total - left - nums[i]) return i;
            left += nums[i];
        }
        return -1;
    }

    public static void main(String[] args) {
        LC0724_FindPivotIndex sol = new LC0724_FindPivotIndex();
        System.out.println(sol.pivotIndex(new int[]{1, 7, 3, 6, 5, 6})); // 3
    }
}
""")
    ],
    7: [
        ("LC0896_MonotonicArray.java", "LC0896 Monotonic Array", """/**
 * Problem: 896. Monotonic Array
 * Difficulty: Easy
 * Category: Array
 *
 * Algorithm:
 * Single pass tracking two flags inc and dec across adjacent pairs.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0896_MonotonicArray {
    public boolean isMonotonic(int[] nums) {
        boolean inc = true, dec = true;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] > nums[i - 1]) dec = false;
            if (nums[i] < nums[i - 1]) inc = false;
        }
        return inc || dec;
    }

    public static void main(String[] args) {
        LC0896_MonotonicArray sol = new LC0896_MonotonicArray();
        System.out.println(sol.isMonotonic(new int[]{1, 2, 2, 3})); // true
    }
}
"""),
        ("LC0905_SortArrayByParity.java", "LC0905 Sort Array By Parity", """import java.util.*;

/**
 * Problem: 905. Sort Array By Parity
 * Difficulty: Easy
 * Category: Array, Two Pointers, Sorting
 *
 * Algorithm:
 * In-place two-pointer partition pushing even integers left and odd integers right.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0905_SortArrayByParity {
    public int[] sortArrayByParity(int[] nums) {
        int l = 0, r = nums.length - 1;
        while (l < r) {
            if ((nums[l] & 1) == 1 && (nums[r] & 1) == 0) {
                int tmp = nums[l]; nums[l] = nums[r]; nums[r] = tmp;
            }
            if ((nums[l] & 1) == 0) l++;
            if ((nums[r] & 1) == 1) r--;
        }
        return nums;
    }

    public static void main(String[] args) {
        LC0905_SortArrayByParity sol = new LC0905_SortArrayByParity();
        System.out.println(Arrays.toString(sol.sortArrayByParity(new int[]{3, 1, 2, 4})));
    }
}
"""),
        ("LC0922_SortArrayByParityII.java", "LC0922 Sort Array By Parity II", """import java.util.*;

/**
 * Problem: 922. Sort Array By Parity II
 * Difficulty: Easy
 * Category: Array, Two Pointers, Sorting
 *
 * Algorithm:
 * Dual pointers on even and odd indices swapping whenever nums[even] is odd and nums[odd] is even.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0922_SortArrayByParityII {
    public int[] sortArrayByParityII(int[] nums) {
        int oddIdx = 1;
        for (int evenIdx = 0; evenIdx < nums.length; evenIdx += 2) {
            if ((nums[evenIdx] & 1) == 1) {
                while ((nums[oddIdx] & 1) == 1) oddIdx += 2;
                int tmp = nums[evenIdx]; nums[evenIdx] = nums[oddIdx]; nums[oddIdx] = tmp;
            }
        }
        return nums;
    }

    public static void main(String[] args) {
        LC0922_SortArrayByParityII sol = new LC0922_SortArrayByParityII();
        System.out.println(Arrays.toString(sol.sortArrayByParityII(new int[]{4, 2, 5, 7})));
    }
}
"""),
        ("LC0977_SquaresOfASortedArray.java", "LC0977 Squares of a Sorted Array", """import java.util.*;

/**
 * Problem: 977. Squares of a Sorted Array
 * Difficulty: Easy
 * Category: Array, Two Pointers, Sorting
 *
 * Algorithm:
 * Two pointers at extremes compare absolute values and fill result backward from largest square.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(N)
 */
public class LC0977_SquaresOfASortedArray {
    public int[] sortedSquares(int[] nums) {
        int n = nums.length, l = 0, r = n - 1, pos = n - 1;
        int[] out = new int[n];
        while (l <= r) {
            if (Math.abs(nums[l]) > Math.abs(nums[r])) {
                out[pos--] = nums[l] * nums[l];
                l++;
            } else {
                out[pos--] = nums[r] * nums[r];
                r--;
            }
        }
        return out;
    }

    public static void main(String[] args) {
        LC0977_SquaresOfASortedArray sol = new LC0977_SquaresOfASortedArray();
        System.out.println(Arrays.toString(sol.sortedSquares(new int[]{-4, -1, 0, 3, 10})));
    }
}
"""),
        ("LC1004_MaxConsecutiveOnesIII.java", "LC1004 Max Consecutive Ones III", """/**
 * Problem: 1004. Max Consecutive Ones III
 * Difficulty: Medium
 * Category: Array, Binary Search, Sliding Window, Prefix Sum
 *
 * Algorithm:
 * Expand sliding window right; advance left pointer when zero count exceeds budget k.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1004_MaxConsecutiveOnesIII {
    public int longestOnes(int[] nums, int k) {
        int left = 0, zeros = 0, best = 0;
        for (int right = 0; right < nums.length; right++) {
            if (nums[right] == 0) zeros++;
            while (zeros > k) {
                if (nums[left++] == 0) zeros--;
            }
            best = Math.max(best, right - left + 1);
        }
        return best;
    }

    public static void main(String[] args) {
        LC1004_MaxConsecutiveOnesIII sol = new LC1004_MaxConsecutiveOnesIII();
        System.out.println(sol.longestOnes(new int[]{1,1,1,0,0,0,1,1,1,1,0}, 2)); // 6
    }
}
"""),
        ("LC1480_RunningSumOf1dArray.java", "LC1480 Running Sum of 1d Array", """import java.util.*;

/**
 * Problem: 1480. Running Sum of 1d Array
 * Difficulty: Easy
 * Category: Array, Prefix Sum
 *
 * Algorithm:
 * Accumulate prefix totals sequentially in-place across indices 1..n-1.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC1480_RunningSumOf1dArray {
    public int[] runningSum(int[] nums) {
        for (int i = 1; i < nums.length; i++) nums[i] += nums[i - 1];
        return nums;
    }

    public static void main(String[] args) {
        LC1480_RunningSumOf1dArray sol = new LC1480_RunningSumOf1dArray();
        System.out.println(Arrays.toString(sol.runningSum(new int[]{1, 2, 3, 4})));
    }
}
""")
    ]
}

/**
 * Problem: 552. Student Attendance Record II
 * Difficulty: Hard
 * Category: Dynamic Programming
 *
 * Algorithm:
 * Finite-state DP counting sequences of length n with 0/1 absences and 0/1/2 trailing lates.
 *
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */
public class LC0552_StudentAttendanceRecordII {
    public int checkRecord(int n) {
        long mod = 1_000_000_007L;
        long[][] cur = new long[2][3];
        cur[0][0] = 1;
        for (int day = 0; day < n; day++) {
            long[][] next = new long[2][3];
            for (int a = 0; a < 2; a++) {
                for (int l = 0; l < 3; l++) {
                    long ways = cur[a][l];
                    if (ways == 0) continue;
                    next[a][0] = (next[a][0] + ways) % mod;
                    if (a == 0) next[1][0] = (next[1][0] + ways) % mod;
                    if (l < 2) next[a][l + 1] = (next[a][l + 1] + ways) % mod;
                }
            }
            cur = next;
        }
        long ans = 0;
        for (int a = 0; a < 2; a++) for (int l = 0; l < 3; l++) ans = (ans + cur[a][l]) % mod;
        return (int) ans;
    }

    public static void main(String[] args) {
        LC0552_StudentAttendanceRecordII sol = new LC0552_StudentAttendanceRecordII();
        System.out.println(sol.checkRecord(2)); // 8
    }
}

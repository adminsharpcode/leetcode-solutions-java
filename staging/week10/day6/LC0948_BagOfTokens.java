import java.util.*;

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

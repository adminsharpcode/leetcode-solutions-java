# LeetCode Solutions in Java 🚀

A curated collection of **203 comprehensive, production-grade Java solutions** to top LeetCode algorithm and data structure problems. Each solution includes problem statement references, algorithmic breakdowns, Big-O time and space complexity analyses, and self-contained executable `main()` test cases.

---

## ⚡ Intelligent Auto-Detector & Mobile Submissions Runner

This repository includes an autonomous **Auto-Detector & Daily Submissions Engine** designed for seamless contribution streaks from Android (Termux) or any desktop environment.

### 📱 One-Command Daily Automation
```bash
./auto_submit.sh
# or: ./run_day.sh
```
- **Self-Detecting**: Scans repository history and automatically detects which problems have already been uploaded and which day is pending.
- **Sequential Commits**: Submits the 6 daily problems sequentially with formatted commit messages (`feat(leetcode): solve LCxxxx ...`).
- **Crash-Safe & Idempotent**: Resumes seamlessly if interrupted without duplicating commits.
- **Zero Configuration Needed**: Run once per day while on mobile/travel and it handles the rest!

To check current progress without submitting:
```bash
./run_day.sh status
```

---

## 📋 Problem Catalog (203 Solutions)

| # | Problem ID | Title | Difficulty | Category / Pattern | Time Complexity | Space Complexity | Solution File |
|---|---|---|---|---|---|---|---|
| 01 | 1 | TwoSum | 🟢 Easy | Algorithms | $O(N)$ | $O(N)$ | [`LC0001_TwoSum.java`](./LC0001_TwoSum.java) |
| 02 | 2 | AddTwoNumbers | 🟡 Medium | Algorithms | $O(max(N, M)$)$ | $O(max(N, M)$)$ | [`LC0002_AddTwoNumbers.java`](./LC0002_AddTwoNumbers.java) |
| 03 | 3 | LongestSubstringWithoutRepeatingCharacters | 🟡 Medium | Algorithms | $O(N)$ | $O(min(N, M)$)$ where M is alphabet size | [`LC0003_LongestSubstringWithoutRepeatingCharacters.java`](./LC0003_LongestSubstringWithoutRepeatingCharacters.java) |
| 04 | 4 | MedianOfTwoSortedArrays | 🔴 Hard | Algorithms | $O(log(min(M, N)$)$)$ | $O(1)$ | [`LC0004_MedianOfTwoSortedArrays.java`](./LC0004_MedianOfTwoSortedArrays.java) |
| 05 | 5 | LongestPalindromicSubstring | 🟡 Medium | Algorithms | $O(N^2)$ | $O(1)$ | [`LC0005_LongestPalindromicSubstring.java`](./LC0005_LongestPalindromicSubstring.java) |
| 06 | 6 | Zigzag Conversion | 🟡 Medium | String | $O(N)$ | $O(N)$ | [`LC0006_ZigzagConversion.java`](./LC0006_ZigzagConversion.java) |
| 07 | 8 | String to Integer (atoi) | 🟡 Medium | Strings, Math | $O(N)$ where N is length of string | $O(1)$ | [`LC0008_StringToIntegerAtoi.java`](./LC0008_StringToIntegerAtoi.java) |
| 08 | 10 | Regular Expression Matching | 🔴 Hard | String, Dynamic Programming, Recursion | $O(M * N)$ | $O(M * N)$ | [`LC0010_RegularExpressionMatching.java`](./LC0010_RegularExpressionMatching.java) |
| 09 | 11 | ContainerWithMostWater | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0011_ContainerWithMostWater.java`](./LC0011_ContainerWithMostWater.java) |
| 10 | 12 | Integer to Roman | 🟡 Medium | Hash Table, Math, String | $O(1)$ bounded by 3999 | $O(1)$ | [`LC0012_IntegerToRoman.java`](./LC0012_IntegerToRoman.java) |
| 11 | 13 | Roman to Integer | 🟢 Easy | Hash Table, Math, String | $O(N)$ | $O(1)$ | [`LC0013_RomanToInteger.java`](./LC0013_RomanToInteger.java) |
| 12 | 14 | Longest Common Prefix | 🟢 Easy | Strings | $O(S)$ where S is the sum of all characters in strings | $O(1)$ | [`LC0014_LongestCommonPrefix.java`](./LC0014_LongestCommonPrefix.java) |
| 13 | 15 | ThreeSum | 🟡 Medium | Algorithms | $O(N^2)$ | $O(1)$ auxiliary (ignoring output)$ | [`LC0015_ThreeSum.java`](./LC0015_ThreeSum.java) |
| 14 | 16 | 3SumClosest | 🟡 Medium | Algorithms | $O(N^2)$ | $O(1)$ | [`LC0016_3SumClosest.java`](./LC0016_3SumClosest.java) |
| 15 | 17 | LetterCombinationsOfAPhoneNumber | 🟡 Medium | Algorithms | $O(4^N)$ | $O(N)$ | [`LC0017_LetterCombinationsOfAPhoneNumber.java`](./LC0017_LetterCombinationsOfAPhoneNumber.java) |
| 16 | 18 | 4Sum | 🟡 Medium | Array, Two Pointers, Sorting | $O(N^3)$ | $O(1)$ auxiliary (ignoring output list)$ | [`LC0018_4Sum.java`](./LC0018_4Sum.java) |
| 17 | 19 | RemoveNthNodeFromEndOfList | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0019_RemoveNthNodeFromEndOfList.java`](./LC0019_RemoveNthNodeFromEndOfList.java) |
| 18 | 20 | ValidParentheses | 🟢 Easy | Algorithms | $O(N)$ | $O(N)$ | [`LC0020_ValidParentheses.java`](./LC0020_ValidParentheses.java) |
| 19 | 21 | MergeTwoSortedLists | 🟢 Easy | Algorithms | $O(N + M)$ | $O(1)$ | [`LC0021_MergeTwoSortedLists.java`](./LC0021_MergeTwoSortedLists.java) |
| 20 | 22 | GenerateParentheses | 🟡 Medium | Algorithms | $O(4^N / sqrt(N)$)$ (N-th Catalan number)$ | $O(N)$ | [`LC0022_GenerateParentheses.java`](./LC0022_GenerateParentheses.java) |
| 21 | 23 | MergeKSortedLists | 🔴 Hard | Algorithms | $O(N log k)$ where N is total nodes, k is number of lists | $O(k)$ for heap | [`LC0023_MergeKSortedLists.java`](./LC0023_MergeKSortedLists.java) |
| 22 | 24 | SwapNodesInPairs | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0024_SwapNodesInPairs.java`](./LC0024_SwapNodesInPairs.java) |
| 23 | 26 | RemoveDuplicatesFromSortedArray | 🟢 Easy | Algorithms | $O(N)$ | $O(1)$ | [`LC0026_RemoveDuplicatesFromSortedArray.java`](./LC0026_RemoveDuplicatesFromSortedArray.java) |
| 24 | 27 | Remove Element | 🟢 Easy | Array, Two Pointers | $O(N)$ | $O(1)$ | [`LC0027_RemoveElement.java`](./LC0027_RemoveElement.java) |
| 25 | 28 | Find the Index of the First Occurrence in a String | 🟢 Easy | Strings, Two Pointers, String Matching (KMP) | $O(N + M)$ where N = haystack.length()$, M = needle.length()$ | $O(M)$ for LPS array | [`LC0028_FindTheIndexOfTheFirstOccurrenceInAString.java`](./LC0028_FindTheIndexOfTheFirstOccurrenceInAString.java) |
| 26 | 29 | Divide Two Integers | 🟡 Medium | Math, Bit Manipulation | $O(log^2(N)$)$ or $O(32)$ | $O(1)$ | [`LC0029_DivideTwoIntegers.java`](./LC0029_DivideTwoIntegers.java) |
| 27 | 30 | Substring with Concatenation of All Words | 🔴 Hard | Hash Table, String, Sliding Window | $O(N * L)$ | $O(C * L)$ | [`LC0030_SubstringConcatenation.java`](./LC0030_SubstringConcatenation.java) |
| 28 | 33 | SearchInRotatedSortedArray | 🟡 Medium | Algorithms | $O(log N)$ | $O(1)$ | [`LC0033_SearchInRotatedSortedArray.java`](./LC0033_SearchInRotatedSortedArray.java) |
| 29 | 34 | FindFirstAndLastPositionOfElementInSortedArray | 🟡 Medium | Algorithms | $O(log N)$ | $O(1)$ | [`LC0034_FindFirstAndLastPositionOfElementInSortedArray.java`](./LC0034_FindFirstAndLastPositionOfElementInSortedArray.java) |
| 30 | 35 | SearchInsertPosition | 🟢 Easy | Algorithms | $O(log N)$ | $O(1)$ | [`LC0035_SearchInsertPosition.java`](./LC0035_SearchInsertPosition.java) |
| 31 | 36 | Valid Sudoku | 🟡 Medium | Array, Hash Table, Matrix | $O(1)$ fixed 9x9 board = 81 cells | $O(1)$ fixed 9x9 board | [`LC0036_ValidSudoku.java`](./LC0036_ValidSudoku.java) |
| 32 | 37 | Sudoku Solver | 🔴 Hard | Array, Hash Table, Backtracking, Matrix | $O(9^M)$ | $O(M)$ | [`LC0037_SudokuSolver.java`](./LC0037_SudokuSolver.java) |
| 33 | 39 | CombinationSum | 🟡 Medium | Algorithms | $O(2^(Target / Min_Candidate)$)$ | $O(Target / Min_Candidate)$ | [`LC0039_CombinationSum.java`](./LC0039_CombinationSum.java) |
| 34 | 40 | CombinationSumII | 🟡 Medium | Algorithms | $O(2^N)$ | $O(N)$ | [`LC0040_CombinationSumII.java`](./LC0040_CombinationSumII.java) |
| 35 | 42 | TrappingRainWater | 🔴 Hard | Algorithms | $O(N)$ | $O(1)$ | [`LC0042_TrappingRainWater.java`](./LC0042_TrappingRainWater.java) |
| 36 | 43 | Multiply Strings | 🟡 Medium | Math, String, Simulation | $O(N * M)$ | $O(N + M)$ | [`LC0043_MultiplyStrings.java`](./LC0043_MultiplyStrings.java) |
| 37 | 44 | Wildcard Matching | 🔴 Hard | String, Dynamic Programming, Greedy | $O(M * N)$ | $O(M * N)$ | [`LC0044_WildcardMatching.java`](./LC0044_WildcardMatching.java) |
| 38 | 45 | Jump Game II | 🟡 Medium | Array, Dynamic Programming, Greedy | $O(N)$ | $O(1)$ | [`LC0045_JumpGameII.java`](./LC0045_JumpGameII.java) |
| 39 | 46 | Permutations | 🟡 Medium | Algorithms | $O(N * N!)$ | $O(N)$ recursion stack | [`LC0046_Permutations.java`](./LC0046_Permutations.java) |
| 40 | 47 | Permutations II | 🟡 Medium | Array, Backtracking, Sorting | $O(N * N!)$ | $O(N)$ | [`LC0047_PermutationsII.java`](./LC0047_PermutationsII.java) |
| 41 | 48 | RotateImage | 🟡 Medium | Algorithms | $O(N^2)$ | $O(1)$ in-place | [`LC0048_RotateImage.java`](./LC0048_RotateImage.java) |
| 42 | 49 | GroupAnagrams | 🟡 Medium | Algorithms | $O(N * K)$ where K is max string length | $O(N * K)$ | [`LC0049_GroupAnagrams.java`](./LC0049_GroupAnagrams.java) |
| 43 | 51 | N-Queens | 🔴 Hard | Array, Backtracking | $O(N!)$ | $O(N^2)$ | [`LC0051_NQueens.java`](./LC0051_NQueens.java) |
| 44 | 52 | N-Queens II | 🔴 Hard | Backtracking | $O(N!)$ | $O(N)$ | [`LC0052_NQueensII.java`](./LC0052_NQueensII.java) |
| 45 | 53 | MaximumSubarray | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0053_MaximumSubarray.java`](./LC0053_MaximumSubarray.java) |
| 46 | 54 | SpiralMatrix | 🟡 Medium | Algorithms | $O(M * N)$ | $O(1)$ | [`LC0054_SpiralMatrix.java`](./LC0054_SpiralMatrix.java) |
| 47 | 55 | JumpGame | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0055_JumpGame.java`](./LC0055_JumpGame.java) |
| 48 | 56 | MergeIntervals | 🟡 Medium | Algorithms | $O(N log N)$ | $O(N)$ | [`LC0056_MergeIntervals.java`](./LC0056_MergeIntervals.java) |
| 49 | 57 | Insert Interval | 🟡 Medium | Array, Intervals | $O(N)$ | $O(N)$ for output | [`LC0057_InsertInterval.java`](./LC0057_InsertInterval.java) |
| 50 | 58 | Length of Last Word | 🟢 Easy | String | $O(N)$ | $O(1)$ | [`LC0058_LengthOfLastWord.java`](./LC0058_LengthOfLastWord.java) |
| 51 | 61 | RotateList | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0061_RotateList.java`](./LC0061_RotateList.java) |
| 52 | 62 | UniquePaths | 🟡 Medium | Algorithms | $O(M * N)$ | $O(N)$ | [`LC0062_UniquePaths.java`](./LC0062_UniquePaths.java) |
| 53 | 63 | Unique Paths II | 🟡 Medium | Array, Dynamic Programming, Matrix | $O(M * N)$ | $O(N)$ | [`LC0063_UniquePathsII.java`](./LC0063_UniquePathsII.java) |
| 54 | 64 | MinimumPathSum | 🟡 Medium | Algorithms | $O(M * N)$ | $O(1)$ in-place | [`LC0064_MinimumPathSum.java`](./LC0064_MinimumPathSum.java) |
| 55 | 66 | Plus One | 🟢 Easy | Array, Math | $O(N)$ where N is number of digits | $O(1)$ in-place (or $O(N)$ only if all digits are 9)$ | [`LC0066_PlusOne.java`](./LC0066_PlusOne.java) |
| 56 | 69 | Sqrt(x) | 🟢 Easy | Math, Binary Search | $O(log x)$ | $O(1)$ | [`LC0069_Sqrtx.java`](./LC0069_Sqrtx.java) |
| 57 | 70 | ClimbingStairs | 🟢 Easy | Algorithms | $O(N)$ | $O(1)$ | [`LC0070_ClimbingStairs.java`](./LC0070_ClimbingStairs.java) |
| 58 | 72 | EditDistance | 🟡 Medium | Algorithms | $O(M * N)$ | $O(N)$ | [`LC0072_EditDistance.java`](./LC0072_EditDistance.java) |
| 59 | 73 | SetMatrixZeroes | 🟡 Medium | Algorithms | $O(M * N)$ | $O(1)$ | [`LC0073_SetMatrixZeroes.java`](./LC0073_SetMatrixZeroes.java) |
| 60 | 74 | SearchA2DMatrix | 🟡 Medium | Algorithms | $O(log(M * N)$)$ | $O(1)$ | [`LC0074_SearchA2DMatrix.java`](./LC0074_SearchA2DMatrix.java) |
| 61 | 75 | SortColors | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0075_SortColors.java`](./LC0075_SortColors.java) |
| 62 | 76 | MinimumWindowSubstring | 🔴 Hard | Algorithms | $O(S + T)$ | $O(S + T)$ | [`LC0076_MinimumWindowSubstring.java`](./LC0076_MinimumWindowSubstring.java) |
| 63 | 77 | Combinations | 🟡 Medium | Backtracking | $O(C(n, k)$)$ | $O(k)$ recursion stack | [`LC0077_Combinations.java`](./LC0077_Combinations.java) |
| 64 | 78 | Subsets | 🟡 Medium | Algorithms | $O(N * 2^N)$ | $O(N)$ | [`LC0078_Subsets.java`](./LC0078_Subsets.java) |
| 65 | 79 | WordSearch | 🟡 Medium | Algorithms | $O(M * N * 3^L)$ where L is length of word | $O(L)$ recursion stack depth | [`LC0079_WordSearch.java`](./LC0079_WordSearch.java) |
| 66 | 80 | Remove Duplicates from Sorted Array II | 🟡 Medium | Array, Two Pointers | $O(N)$ | $O(1)$ | [`LC0080_RemoveDuplicatesFromSortedArrayII.java`](./LC0080_RemoveDuplicatesFromSortedArrayII.java) |
| 67 | 81 | Search in Rotated Sorted Array II | 🟡 Medium | Array, Binary Search | $O(log N)$ average, $O(N)$ worst-case with all duplicates | $O(1)$ | [`LC0081_SearchInRotatedSortedArrayII.java`](./LC0081_SearchInRotatedSortedArrayII.java) |
| 68 | 82 | Remove Duplicates from Sorted List II | 🟡 Medium | Linked List, Two Pointers | $O(N)$ | $O(1)$ | [`LC0082_RemoveDuplicatesFromSortedListII.java`](./LC0082_RemoveDuplicatesFromSortedListII.java) |
| 69 | 83 | Remove Duplicates from Sorted List | 🟢 Easy | Linked List | $O(N)$ | $O(1)$ | [`LC0083_RemoveDuplicatesFromSortedList.java`](./LC0083_RemoveDuplicatesFromSortedList.java) |
| 70 | 84 | LargestRectangleInHistogram | 🔴 Hard | Algorithms | $O(N)$ | $O(N)$ | [`LC0084_LargestRectangleInHistogram.java`](./LC0084_LargestRectangleInHistogram.java) |
| 71 | 85 | Maximal Rectangle | 🔴 Hard | Array, Dynamic Programming, Stack, Matrix, Monotonic Stack | $O(M * N)$ | $O(N)$ | [`LC0085_MaximalRectangle.java`](./LC0085_MaximalRectangle.java) |
| 72 | 86 | Partition List | 🟡 Medium | Linked List, Two Pointers | $O(N)$ | $O(1)$ | [`LC0086_PartitionList.java`](./LC0086_PartitionList.java) |
| 73 | 88 | Merge Sorted Array | 🟢 Easy | Array, Two Pointers, Sorting | $O(M + N)$ | $O(1)$ | [`LC0088_MergeSortedArray.java`](./LC0088_MergeSortedArray.java) |
| 74 | 90 | Subsets II | 🟡 Medium | Array, Backtracking, Bit Manipulation | $O(N * 2^N)$ | $O(N)$ recursion stack | [`LC0090_SubsetsII.java`](./LC0090_SubsetsII.java) |
| 75 | 91 | DecodeWays | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0091_DecodeWays.java`](./LC0091_DecodeWays.java) |
| 76 | 92 | Reverse Linked List II | 🟡 Medium | Linked List | $O(N)$ | $O(1)$ | [`LC0092_ReverseLinkedListII.java`](./LC0092_ReverseLinkedListII.java) |
| 77 | 93 | Restore IP Addresses | 🟡 Medium | String, Backtracking | $O(1)$ | $O(1)$ | [`LC0093_RestoreIPAddresses.java`](./LC0093_RestoreIPAddresses.java) |
| 78 | 97 | Interleaving String | 🟡 Medium | String, Dynamic Programming | $O(M * N)$ | $O(M * N)$ (or $O(N)$ space optimized)$ | [`LC0097_InterleavingString.java`](./LC0097_InterleavingString.java) |
| 79 | 98 | ValidateBinarySearchTree | 🟡 Medium | Algorithms | $O(N)$ | $O(H)$ call stack height | [`LC0098_ValidateBinarySearchTree.java`](./LC0098_ValidateBinarySearchTree.java) |
| 80 | 100 | SameTree | 🟢 Easy | Algorithms | $O(N)$ | $O(H)$ where H is tree height | [`LC0100_SameTree.java`](./LC0100_SameTree.java) |
| 81 | 101 | SymmetricTree | 🟢 Easy | Algorithms | $O(N)$ | $O(H)$ where H is tree height | [`LC0101_SymmetricTree.java`](./LC0101_SymmetricTree.java) |
| 82 | 102 | BinaryTreeLevelOrderTraversal | 🟡 Medium | Algorithms | $O(N)$ | $O(N)$ | [`LC0102_BinaryTreeLevelOrderTraversal.java`](./LC0102_BinaryTreeLevelOrderTraversal.java) |
| 83 | 103 | BinaryTreeZigzagLevelOrderTraversal | 🟡 Medium | Algorithms | $O(N)$ | $O(N)$ | [`LC0103_BinaryTreeZigzagLevelOrderTraversal.java`](./LC0103_BinaryTreeZigzagLevelOrderTraversal.java) |
| 84 | 104 | MaximumDepthOfBinaryTree | 🟢 Easy | Algorithms | $O(N)$ | $O(H)$ where H is tree height | [`LC0104_MaximumDepthOfBinaryTree.java`](./LC0104_MaximumDepthOfBinaryTree.java) |
| 85 | 105 | ConstructBinaryTreeFromPreorderAndInorderTraversal | 🟡 Medium | Algorithms | $O(N)$ | $O(N)$ | [`LC0105_ConstructBinaryTreeFromPreorderAndInorderTraversal.java`](./LC0105_ConstructBinaryTreeFromPreorderAndInorderTraversal.java) |
| 86 | 108 | Convert Sorted Array to Binary Search Tree | 🟢 Easy | Tree, Binary Search Tree, Binary Tree, Divide and Conquer | $O(N)$ | $O(log N)$ recursion stack | [`LC0108_ConvertSortedArrayToBST.java`](./LC0108_ConvertSortedArrayToBST.java) |
| 87 | 110 | BalancedBinaryTree | 🟢 Easy | Algorithms | $O(N)$ | $O(H)$ where H is tree height | [`LC0110_BalancedBinaryTree.java`](./LC0110_BalancedBinaryTree.java) |
| 88 | 111 | Minimum Depth of Binary Tree | 🟢 Easy | Tree, Depth-First Search, Breadth-First Search, Binary Tree | $O(N)$ | $O(N)$ | [`LC0111_MinimumDepthOfBinaryTree.java`](./LC0111_MinimumDepthOfBinaryTree.java) |
| 89 | 112 | Path Sum | 🟢 Easy | Tree, Depth-First Search, Binary Tree | $O(N)$ | $O(H)$ where H is tree height | [`LC0112_PathSum.java`](./LC0112_PathSum.java) |
| 90 | 113 | Path Sum II | 🟡 Medium | Tree, Backtracking, Depth-First Search, Binary Tree | $O(N)$ | $O(H)$ recursion stack | [`LC0113_PathSumII.java`](./LC0113_PathSumII.java) |
| 91 | 115 | Distinct Subsequences | 🔴 Hard | String, Dynamic Programming | $O(M * N)$ | $O(M * N)$ | [`LC0115_DistinctSubsequences.java`](./LC0115_DistinctSubsequences.java) |
| 92 | 120 | Triangle | 🟡 Medium | Algorithms | $O(N^2)$ | $O(N)$ | [`LC0120_Triangle.java`](./LC0120_Triangle.java) |
| 93 | 121 | BestTimeToBuyAndSellStock | 🟢 Easy | Algorithms | $O(N)$ | $O(1)$ | [`LC0121_BestTimeToBuyAndSellStock.java`](./LC0121_BestTimeToBuyAndSellStock.java) |
| 94 | 124 | BinaryTreeMaximumPathSum | 🔴 Hard | Algorithms | $O(N)$ | $O(H)$ recursion height | [`LC0124_BinaryTreeMaximumPathSum.java`](./LC0124_BinaryTreeMaximumPathSum.java) |
| 95 | 125 | Valid Palindrome | 🟢 Easy | Two Pointers, String | $O(N)$ | $O(1)$ | [`LC0125_ValidPalindrome.java`](./LC0125_ValidPalindrome.java) |
| 96 | 127 | Word Ladder | 🔴 Hard | Breadth-First Search, Hash Table, String | $O(M^2 * N)$ where M is word length and N is word list size | $O(M * N)$ | [`LC0127_WordLadder.java`](./LC0127_WordLadder.java) |
| 97 | 128 | LongestConsecutiveSequence | 🟡 Medium | Algorithms | $O(N)$ | $O(N)$ | [`LC0128_LongestConsecutiveSequence.java`](./LC0128_LongestConsecutiveSequence.java) |
| 98 | 129 | Sum Root to Leaf Numbers | 🟡 Medium | Tree, Depth-First Search, Binary Tree | $O(N)$ | $O(H)$ | [`LC0129_SumRootToLeafNumbers.java`](./LC0129_SumRootToLeafNumbers.java) |
| 99 | 130 | Surrounded Regions | 🟡 Medium | Depth-First Search, Breadth-First Search, Matrix | $O(M * N)$ | $O(M * N)$ recursion stack | [`LC0130_SurroundedRegions.java`](./LC0130_SurroundedRegions.java) |
| 100 | 131 | Palindrome Partitioning | 🟡 Medium | String, Dynamic Programming, Backtracking | $O(N * 2^N)$ | $O(N)$ | [`LC0131_PalindromePartitioning.java`](./LC0131_PalindromePartitioning.java) |
| 101 | 132 | Palindrome Partitioning II | 🔴 Hard | String, Dynamic Programming | $O(N^2)$ | $O(N^2)$ | [`LC0132_PalindromePartitioningII.java`](./LC0132_PalindromePartitioningII.java) |
| 102 | 133 | CloneGraph | 🟡 Medium | Algorithms | $O(V + E)$ | $O(V)$ | [`LC0133_CloneGraph.java`](./LC0133_CloneGraph.java) |
| 103 | 134 | Gas Station | 🟡 Medium | Array, Greedy | $O(N)$ | $O(1)$ | [`LC0134_GasStation.java`](./LC0134_GasStation.java) |
| 104 | 138 | CopyListWithRandomPointer | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0138_CopyListWithRandomPointer.java`](./LC0138_CopyListWithRandomPointer.java) |
| 105 | 139 | WordBreak | 🟡 Medium | Algorithms | $O(N^3)$ (string substring hashing)$ | $O(N + M)$ | [`LC0139_WordBreak.java`](./LC0139_WordBreak.java) |
| 106 | 141 | LinkedListCycle | 🟢 Easy | Algorithms | $O(N)$ | $O(1)$ | [`LC0141_LinkedListCycle.java`](./LC0141_LinkedListCycle.java) |
| 107 | 142 | LinkedListCycleII | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0142_LinkedListCycleII.java`](./LC0142_LinkedListCycleII.java) |
| 108 | 143 | ReorderList | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0143_ReorderList.java`](./LC0143_ReorderList.java) |
| 109 | 146 | LRUCache | 🟡 Medium | Algorithms | $O(1)$ for both get and put | $O(capacity)$ | [`LC0146_LRUCache.java`](./LC0146_LRUCache.java) |
| 110 | 150 | EvaluateReversePolishNotation | 🟡 Medium | Algorithms | $O(N)$ | $O(N)$ | [`LC0150_EvaluateReversePolishNotation.java`](./LC0150_EvaluateReversePolishNotation.java) |
| 111 | 152 | MaximumProductSubarray | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0152_MaximumProductSubarray.java`](./LC0152_MaximumProductSubarray.java) |
| 112 | 153 | FindMinimumInRotatedSortedArray | 🟡 Medium | Algorithms | $O(log N)$ | $O(1)$ | [`LC0153_FindMinimumInRotatedSortedArray.java`](./LC0153_FindMinimumInRotatedSortedArray.java) |
| 113 | 155 | MinStack | 🟡 Medium | Algorithms | $O(1)$ for all operations | $O(N)$ | [`LC0155_MinStack.java`](./LC0155_MinStack.java) |
| 114 | 159 | Longest Substring with At Most Two Distinct Characters | 🟡 Medium | Hash Table, String, Sliding Window | $O(N)$ | $O(1)$ | [`LC0159_LongestSubstringTwoDistinct.java`](./LC0159_LongestSubstringTwoDistinct.java) |
| 115 | 160 | Intersection of Two Linked Lists | 🟢 Easy | Linked List, Two Pointers | $O(N + M)$ | $O(1)$ | [`LC0160_IntersectionOfTwoLinkedLists.java`](./LC0160_IntersectionOfTwoLinkedLists.java) |
| 116 | 162 | Find Peak Element | 🟡 Medium | Array, Binary Search | $O(log N)$ | $O(1)$ | [`LC0162_FindPeakElement.java`](./LC0162_FindPeakElement.java) |
| 117 | 167 | TwoSumIIInputArrayIsSorted | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0167_TwoSumIIInputArrayIsSorted.java`](./LC0167_TwoSumIIInputArrayIsSorted.java) |
| 118 | 188 | Best Time to Buy and Sell Stock IV | 🔴 Hard | Array, Dynamic Programming | $O(k * N)$ | $O(k)$ | [`LC0188_BestTimeToBuyAndSellStockIV.java`](./LC0188_BestTimeToBuyAndSellStockIV.java) |
| 119 | 189 | RotateArray | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0189_RotateArray.java`](./LC0189_RotateArray.java) |
| 120 | 190 | Reverse Bits | 🟢 Easy | Divide and Conquer, Bit Manipulation | $O(1)$ - exactly 32 bit operations | $O(1)$ | [`LC0190_ReverseBits.java`](./LC0190_ReverseBits.java) |
| 121 | 191 | Number of 1 Bits | 🟢 Easy | Divide and Conquer, Bit Manipulation | $O(k)$ where k is the number of 1-bits (<= 32)$ | $O(1)$ | [`LC0191_NumberOf1Bits.java`](./LC0191_NumberOf1Bits.java) |
| 122 | 198 | HouseRobber | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ | [`LC0198_HouseRobber.java`](./LC0198_HouseRobber.java) |
| 123 | 199 | Binary Tree Right Side View | 🟡 Medium | Tree, Depth-First Search, Breadth-First Search, Binary Tree | $O(N)$ | $O(D)$ where D is max diameter of tree | [`LC0199_BinaryTreeRightSideView.java`](./LC0199_BinaryTreeRightSideView.java) |
| 124 | 200 | NumberOfIslands | 🟡 Medium | Algorithms | $O(M * N)$ | $O(M * N)$ worst-case recursion stack | [`LC0200_NumberOfIslands.java`](./LC0200_NumberOfIslands.java) |
| 125 | 202 | Happy Number | 🟢 Easy | Hash Table, Math, Two Pointers | $O(log N)$ | $O(1)$ with Floyd's algorithm | [`LC0202_HappyNumber.java`](./LC0202_HappyNumber.java) |
| 126 | 203 | Remove Linked List Elements | 🟢 Easy | Linked List, Recursion | $O(N)$ | $O(1)$ | [`LC0203_RemoveLinkedListElements.java`](./LC0203_RemoveLinkedListElements.java) |
| 127 | 206 | ReverseLinkedList | 🟢 Easy | Algorithms | $O(N)$ | $O(1)$ | [`LC0206_ReverseLinkedList.java`](./LC0206_ReverseLinkedList.java) |
| 128 | 207 | CourseSchedule | 🟡 Medium | Algorithms | $O(V + E)$ | $O(V + E)$ | [`LC0207_CourseSchedule.java`](./LC0207_CourseSchedule.java) |
| 129 | 208 | ImplementTrie | 🟡 Medium | Algorithms | $O(L)$ for insert, search, and startsWith (L = word length)$ | $O(Total inserted characters * 26)$ | [`LC0208_ImplementTrie.java`](./LC0208_ImplementTrie.java) |
| 130 | 209 | Minimum Size Subarray Sum | 🟡 Medium | Array, Binary Search, Sliding Window | $O(N)$ | $O(1)$ | [`LC0209_MinimumSizeSubarraySum.java`](./LC0209_MinimumSizeSubarraySum.java) |
| 131 | 210 | CourseScheduleII | 🟡 Medium | Algorithms | $O(V + E)$ | $O(V + E)$ | [`LC0210_CourseScheduleII.java`](./LC0210_CourseScheduleII.java) |
| 132 | 211 | Design Add and Search Words Data Structure | 🟡 Medium | String, Depth-First Search, Design, Trie | Add: $O(M)$, Search: $O(26^M)$ worst-case wildcard, $O(M)$ without dots | $O(Total characters in words)$ | [`LC0211_DesignAddSearchWords.java`](./LC0211_DesignAddSearchWords.java) |
| 133 | 212 | Word Search II | 🔴 Hard | Array, String, Backtracking, Trie, Matrix | $O(M * N * 4^(max_word_len)$)$ | $O(Trie nodes)$ | [`LC0212_WordSearchII.java`](./LC0212_WordSearchII.java) |
| 134 | 213 | House Robber II | 🟡 Medium | Array, Dynamic Programming | $O(N)$ | $O(1)$ | [`LC0213_HouseRobberII.java`](./LC0213_HouseRobberII.java) |
| 135 | 215 | KthLargestElementInAnArray | 🟡 Medium | Algorithms | $O(N log K)$ | $O(K)$ | [`LC0215_KthLargestElementInAnArray.java`](./LC0215_KthLargestElementInAnArray.java) |
| 136 | 221 | Maximal Square | 🟡 Medium | Array, Dynamic Programming, Matrix | $O(M * N)$ | $O(M * N)$ | [`LC0221_MaximalSquare.java`](./LC0221_MaximalSquare.java) |
| 137 | 225 | ImplementStackUsingQueues | 🟢 Easy | Algorithms | push: $O(N)$, pop/top/empty: $O(1)$ | $O(N)$ | [`LC0225_ImplementStackUsingQueues.java`](./LC0225_ImplementStackUsingQueues.java) |
| 138 | 226 | InvertBinaryTree | 🟢 Easy | Algorithms | $O(N)$ | $O(H)$ where H is tree height | [`LC0226_InvertBinaryTree.java`](./LC0226_InvertBinaryTree.java) |
| 139 | 230 | KthSmallestElementInABST | 🟡 Medium | Algorithms | $O(H + K)$ | $O(H)$ where H is tree height | [`LC0230_KthSmallestElementInABST.java`](./LC0230_KthSmallestElementInABST.java) |
| 140 | 231 | Power of Two | 🟢 Easy | Math, Bit Manipulation, Recursion | $O(1)$ | $O(1)$ | [`LC0231_PowerOfTwo.java`](./LC0231_PowerOfTwo.java) |
| 141 | 232 | ImplementQueueUsingStacks | 🟢 Easy | Algorithms | Amortized $O(1)$ for pop and peek, $O(1)$ for push | $O(N)$ | [`LC0232_ImplementQueueUsingStacks.java`](./LC0232_ImplementQueueUsingStacks.java) |
| 142 | 234 | PalindromeLinkedList | 🟢 Easy | Algorithms | $O(N)$ | $O(1)$ | [`LC0234_PalindromeLinkedList.java`](./LC0234_PalindromeLinkedList.java) |
| 143 | 236 | LowestCommonAncestorOfABinaryTree | 🟡 Medium | Algorithms | $O(N)$ | $O(H)$ where H is tree height | [`LC0236_LowestCommonAncestorOfABinaryTree.java`](./LC0236_LowestCommonAncestorOfABinaryTree.java) |
| 144 | 238 | ProductOfArrayExceptSelf | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ auxiliary space (output array does not count toward memory)$ | [`LC0238_ProductOfArrayExceptSelf.java`](./LC0238_ProductOfArrayExceptSelf.java) |
| 145 | 239 | Sliding Window Maximum | 🔴 Hard | Array, Queue, Sliding Window, Heap, Monotonic Queue | $O(N)$ | $O(k)$ | [`LC0239_SlidingWindowMaximum.java`](./LC0239_SlidingWindowMaximum.java) |
| 146 | 240 | SearchA2DMatrixII | 🟡 Medium | Algorithms | $O(M + N)$ | $O(1)$ | [`LC0240_SearchA2DMatrixII.java`](./LC0240_SearchA2DMatrixII.java) |
| 147 | 242 | Valid Anagram | 🟢 Easy | Hash Table, String, Sorting | $O(N)$ | $O(1)$ (fixed 26-element array)$ | [`LC0242_ValidAnagram.java`](./LC0242_ValidAnagram.java) |
| 148 | 252 | Meeting Rooms | 🟢 Easy | Array, Sorting | $O(N log N)$ | $O(1)$ | [`LC0252_MeetingRooms.java`](./LC0252_MeetingRooms.java) |
| 149 | 253 | Meeting Rooms II | 🟡 Medium | Array, Two Pointers, Greedy, Sorting, Heap | $O(N log N)$ | $O(N)$ | [`LC0253_MeetingRoomsII.java`](./LC0253_MeetingRoomsII.java) |
| 150 | 260 | Single Number III | 🟡 Medium | Array, Bit Manipulation | $O(N)$ | $O(1)$ | [`LC0260_SingleNumberIII.java`](./LC0260_SingleNumberIII.java) |
| 151 | 261 | Graph Valid Tree | 🟡 Medium | Graph, Union Find, Breadth-First Search | $O(N * alpha(N)$)$ | $O(N)$ | [`LC0261_GraphValidTree.java`](./LC0261_GraphValidTree.java) |
| 152 | 268 | Missing Number | 🟢 Easy | Array, Hash Table, Math, Binary Search, Bit Manipulation, Sorting | $O(N)$ | $O(1)$ | [`LC0268_MissingNumber.java`](./LC0268_MissingNumber.java) |
| 153 | 278 | First Bad Version | 🟢 Easy | Binary Search, Interactive | $O(log N)$ | $O(1)$ | [`LC0278_FirstBadVersion.java`](./LC0278_FirstBadVersion.java) |
| 154 | 279 | Perfect Squares | 🟡 Medium | Math, Dynamic Programming, Breadth-First Search | $O(N * sqrt(N)$)$ | $O(N)$ | [`LC0279_PerfectSquares.java`](./LC0279_PerfectSquares.java) |
| 155 | 283 | Move Zeroes | 🟢 Easy | Array, Two Pointers | $O(N)$ | $O(1)$ | [`LC0283_MoveZeroes.java`](./LC0283_MoveZeroes.java) |
| 156 | 295 | Find Median from Data Stream | 🔴 Hard | Two Heaps, Design, Data Stream | addNum: $O(log N)$, findMedian: $O(1)$ | $O(N)$ | [`LC0295_FindMedianFromDataStream.java`](./LC0295_FindMedianFromDataStream.java) |
| 157 | 297 | Serialize and Deserialize Binary Tree | 🔴 Hard | String, Tree, Depth-First Search, Breadth-First Search, Design, Binary Tree | $O(N)$ | $O(N)$ | [`LC0297_SerializeDeserializeBinaryTree.java`](./LC0297_SerializeDeserializeBinaryTree.java) |
| 158 | 300 | LongestIncreasingSubsequence | 🟡 Medium | Algorithms | $O(N log N)$ | $O(N)$ | [`LC0300_LongestIncreasingSubsequence.java`](./LC0300_LongestIncreasingSubsequence.java) |
| 159 | 309 | Best Time to Buy and Sell Stock with Cooldown | 🟡 Medium | Array, Dynamic Programming | $O(N)$ | $O(1)$ | [`LC0309_BestTimeCooldown.java`](./LC0309_BestTimeCooldown.java) |
| 160 | 310 | Minimum Height Trees | 🟡 Medium | Tree, Breadth-First Search, Graph, Topological Sort | $O(V + E)$ | $O(V + E)$ | [`LC0310_MinimumHeightTrees.java`](./LC0310_MinimumHeightTrees.java) |
| 161 | 316 | Remove Duplicate Letters | 🟡 Medium | String, Stack, Greedy, Monotonic Stack | $O(N)$ | $O(1)$ auxiliary (26 alphabet characters)$ | [`LC0316_RemoveDuplicateLetters.java`](./LC0316_RemoveDuplicateLetters.java) |
| 162 | 322 | CoinChange | 🟡 Medium | Algorithms | $O(Amount * Coins.length)$ | $O(Amount)$ | [`LC0322_CoinChange.java`](./LC0322_CoinChange.java) |
| 163 | 336 | Palindrome Pairs | 🔴 Hard | Array, Hash Table, String, Trie | $O(N * L^2)$ where L is max word length | $O(N * L)$ | [`LC0336_PalindromePairs.java`](./LC0336_PalindromePairs.java) |
| 164 | 338 | Counting Bits | 🟢 Easy | Dynamic Programming, Bit Manipulation | $O(N)$ | $O(1)$ auxiliary (excluding output array)$ | [`LC0338_CountingBits.java`](./LC0338_CountingBits.java) |
| 165 | 347 | TopKFrequentElements | 🟡 Medium | Algorithms | $O(N log K)$ | $O(N + K)$ | [`LC0347_TopKFrequentElements.java`](./LC0347_TopKFrequentElements.java) |
| 166 | 371 | Sum of Two Integers | 🟡 Medium | Math, Bit Manipulation | $O(1)$ - max 32 iterations | $O(1)$ | [`LC0371_SumOfTwoIntegers.java`](./LC0371_SumOfTwoIntegers.java) |
| 167 | 373 | FindKPairsWithSmallestSums | 🟡 Medium | Algorithms | $O(K log(min(N, K)$)$)$ | $O(min(N, K)$)$ | [`LC0373_FindKPairsWithSmallestSums.java`](./LC0373_FindKPairsWithSmallestSums.java) |
| 168 | 394 | Decode String | 🟡 Medium | String, Stack, Recursion | $O(maxK * N)$ | $O(N)$ | [`LC0394_DecodeString.java`](./LC0394_DecodeString.java) |
| 169 | 399 | Evaluate Division | 🟡 Medium | Graph, Depth-First Search, Breadth-First Search, Union Find | $O(Q * (V + E)$)$ | $O(V + E)$ | [`LC0399_EvaluateDivision.java`](./LC0399_EvaluateDivision.java) |
| 170 | 416 | PartitionEqualSubsetSum | 🟡 Medium | Algorithms | $O(N * Target)$ | $O(Target)$ | [`LC0416_PartitionEqualSubsetSum.java`](./LC0416_PartitionEqualSubsetSum.java) |
| 171 | 421 | Maximum XOR of Two Numbers in an Array | 🟡 Medium | Array, Hash Table, Bit Manipulation, Trie | $O(32 * N)$ = $O(N)$ | $O(32 * N)$ = $O(N)$ | [`LC0421_MaximumXOR.java`](./LC0421_MaximumXOR.java) |
| 172 | 424 | LongestRepeatingCharacterReplacement | 🟡 Medium | Algorithms | $O(N)$ | $O(1)$ (26 uppercase English letters)$ | [`LC0424_LongestRepeatingCharacterReplacement.java`](./LC0424_LongestRepeatingCharacterReplacement.java) |
| 173 | 435 | NonOverlappingIntervals | 🟡 Medium | Algorithms | $O(N log N)$ | $O(1)$ | [`LC0435_NonOverlappingIntervals.java`](./LC0435_NonOverlappingIntervals.java) |
| 174 | 450 | Delete Node in a BST | 🟡 Medium | Tree, Binary Search Tree, Binary Tree | $O(H)$ where H is tree height | $O(H)$ recursion stack | [`LC0450_DeleteNodeInBST.java`](./LC0450_DeleteNodeInBST.java) |
| 175 | 452 | Minimum Number of Arrows to Burst Balloons | 🟡 Medium | Array, Greedy, Sorting | $O(N log N)$ | $O(1)$ | [`LC0452_MinArrowsBurstBalloons.java`](./LC0452_MinArrowsBurstBalloons.java) |
| 176 | 472 | Concatenated Words | 🔴 Hard | Array, String, Dynamic Programming, Depth-First Search, Trie | $O(N * L^2)$ | $O(N * L)$ | [`LC0472_ConcatenatedWords.java`](./LC0472_ConcatenatedWords.java) |
| 177 | 494 | Target Sum | 🟡 Medium | Array, Dynamic Programming, Backtracking | $O(N * Sum)$ | $O(Sum)$ | [`LC0494_TargetSum.java`](./LC0494_TargetSum.java) |
| 178 | 496 | Next Greater Element I | 🟢 Easy | Array, Hash Table, Stack, Monotonic Stack | $O(nums1.length + nums2.length)$ | $O(nums2.length)$ | [`LC0496_NextGreaterElementI.java`](./LC0496_NextGreaterElementI.java) |
| 179 | 503 | Next Greater Element II | 🟡 Medium | Array, Stack, Monotonic Stack | $O(N)$ | $O(N)$ | [`LC0503_NextGreaterElementII.java`](./LC0503_NextGreaterElementII.java) |
| 180 | 518 | Coin Change II | 🟡 Medium | Array, Dynamic Programming | $O(amount * coins.length)$ | $O(amount)$ | [`LC0518_CoinChangeII.java`](./LC0518_CoinChangeII.java) |
| 181 | 538 | Convert BST to Greater Tree | 🟡 Medium | Tree, Depth-First Search, Binary Search Tree, Binary Tree | $O(N)$ | $O(H)$ | [`LC0538_ConvertBSTToGreaterTree.java`](./LC0538_ConvertBSTToGreaterTree.java) |
| 182 | 543 | Diameter of Binary Tree | 🟢 Easy | Tree, Depth-First Search, Binary Tree | $O(N)$ | $O(H)$ | [`LC0543_DiameterOfBinaryTree.java`](./LC0543_DiameterOfBinaryTree.java) |
| 183 | 547 | Number of Provinces | 🟡 Medium | Depth-First Search, Breadth-First Search, Union Find, Graph | $O(N^2)$ | $O(N)$ | [`LC0547_NumberOfProvinces.java`](./LC0547_NumberOfProvinces.java) |
| 184 | 567 | Permutation in String | 🟡 Medium | Hash Table, Two Pointers, String, Sliding Window | $O(N)$ | $O(1)$ | [`LC0567_PermutationInString.java`](./LC0567_PermutationInString.java) |
| 185 | 572 | Subtree of Another Tree | 🟢 Easy | Tree, Depth-First Search, String Matching, Binary Tree, Hash Function | $O(M * N)$ | $O(H)$ | [`LC0572_SubtreeOfAnotherTree.java`](./LC0572_SubtreeOfAnotherTree.java) |
| 186 | 621 | Task Scheduler | 🟡 Medium | Array, Hash Table, Greedy, Sorting, Heap, Counting | $O(N)$ | $O(1)$ | [`LC0621_TaskScheduler.java`](./LC0621_TaskScheduler.java) |
| 187 | 632 | Smallest Range Covering Elements from K Lists | 🔴 Hard | Array, Hash Table, Greedy, Sliding Window, Sorting, Heap | $O(N * log K)$ where N is total elements across all lists | $O(K)$ | [`LC0632_SmallestRange.java`](./LC0632_SmallestRange.java) |
| 188 | 643 | Maximum Average Subarray I | 🟢 Easy | Array, Sliding Window | $O(N)$ | $O(1)$ | [`LC0643_MaximumAverageSubarrayI.java`](./LC0643_MaximumAverageSubarrayI.java) |
| 189 | 648 | Replace Words | 🟡 Medium | Array, Hash Table, String, Trie | $O(Dict chars + Sentence chars)$ | $O(Dict chars)$ | [`LC0648_ReplaceWords.java`](./LC0648_ReplaceWords.java) |
| 190 | 652 | Find Duplicate Subtrees | 🟡 Medium | Hash Table, Tree, Depth-First Search, Binary Tree | $O(N)$ | $O(N)$ | [`LC0652_FindDuplicateSubtrees.java`](./LC0652_FindDuplicateSubtrees.java) |
| 191 | 684 | Redundant Connection | 🟡 Medium | Depth-First Search, Breadth-First Search, Union Find, Graph | $O(N * alphaN)$ | $O(N)$ | [`LC0684_RedundantConnection.java`](./LC0684_RedundantConnection.java) |
| 192 | 704 | Binary Search | 🟢 Easy | Array, Binary Search | $O(log N)$ | $O(1)$ | [`LC0704_BinarySearch.java`](./LC0704_BinarySearch.java) |
| 193 | 739 | Daily Temperatures | 🟡 Medium | Array, Stack, Monotonic Stack | $O(N)$ | $O(N)$ | [`LC0739_DailyTemperatures.java`](./LC0739_DailyTemperatures.java) |
| 194 | 743 | Network Delay Time | 🟡 Medium | Depth-First Search, Breadth-First Search, Graph, Heap, Shortest Path | $O(E log V)$ | $O(V + E)$ | [`LC0743_NetworkDelayTime.java`](./LC0743_NetworkDelayTime.java) |
| 195 | 746 | Min Cost Climbing Stairs | 🟢 Easy | Array, Dynamic Programming | $O(N)$ | $O(1)$ | [`LC0746_MinCostClimbingStairs.java`](./LC0746_MinCostClimbingStairs.java) |
| 196 | 763 | Partition Labels | 🟡 Medium | Hash Table, Two Pointers, String, Greedy | $O(N)$ | $O(1)$ | [`LC0763_PartitionLabels.java`](./LC0763_PartitionLabels.java) |
| 197 | 787 | Cheapest Flights Within K Stops | 🟡 Medium | Dynamic Programming, Depth-First Search, Breadth-First Search, Graph, Shortest Path | $O(K * E)$ | $O(V)$ | [`LC0787_CheapestFlightsWithinKStops.java`](./LC0787_CheapestFlightsWithinKStops.java) |
| 198 | 846 | Hand of Straights | 🟡 Medium | Array, Hash Table, Greedy, Sorting | $O(N log N)$ | $O(N)$ | [`LC0846_HandOfStraights.java`](./LC0846_HandOfStraights.java) |
| 199 | 875 | Koko Eating Bananas | 🟡 Medium | Array, Binary Search on Answer | $O(N * log(max(piles)$)$)$ | $O(1)$ | [`LC0875_KokoEatingBananas.java`](./LC0875_KokoEatingBananas.java) |
| 200 | 994 | Rotting Oranges | 🟡 Medium | Array, Breadth-First Search, Matrix | $O(M * N)$ | $O(M * N)$ | [`LC0994_RottingOranges.java`](./LC0994_RottingOranges.java) |
| 201 | 1091 | Shortest Path in Binary Matrix | 🟡 Medium | Array, Breadth-First Search, Matrix | $O(N^2)$ | $O(N^2)$ | [`LC1091_ShortestPathBinaryMatrix.java`](./LC1091_ShortestPathBinaryMatrix.java) |
| 202 | 1143 | Longest Common Subsequence | 🟡 Medium | String, Dynamic Programming | $O(M * N)$ | $O(M * N)$ | [`LC1143_LongestCommonSubsequence.java`](./LC1143_LongestCommonSubsequence.java) |
| 203 | 1584 | Min Cost to Connect All Points | 🟡 Medium | Array, Union Find, Graph, Minimum Spanning Tree | $O(N^2)$ | $O(N)$ | [`LC1584_MinCostConnectAllPoints.java`](./LC1584_MinCostConnectAllPoints.java) |

---

## 🛠 Compilation & Execution

Each Java file is completely standalone and includes its own `main` test runner.

```bash
# Compile any single solution
javac LC0001_TwoSum.java

# Run test cases
java LC0001_TwoSum
```

To compile all files at once:
```bash
javac *.java
```

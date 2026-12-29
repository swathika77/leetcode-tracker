# Last updated: 29/12/2026, 12:10:28
1class Solution:
2    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
3
4        count = 0
5        max_count = 0
6
7        for num in nums:
8
9            if num == 1:
10                count += 1
11
12                if count > max_count:
13                    max_count = count
14
15            else:
16                count = 0
17
18        return max_count
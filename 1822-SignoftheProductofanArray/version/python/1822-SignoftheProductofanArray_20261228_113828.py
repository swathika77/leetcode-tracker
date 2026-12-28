# Last updated: 28/12/2026, 11:38:28
1class Solution:
2    def arraySign(self, nums: List[int]) -> int:
3        count = 0
4
5        for i in nums:
6            if i == 0:
7                return 0
8            elif i < 0:
9                count += 1
10
11        if count % 2 == 0:
12            return 1
13        else:
14            return -1
15
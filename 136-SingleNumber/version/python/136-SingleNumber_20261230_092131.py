# Last updated: 30/12/2026, 09:21:31
1class Solution:
2    def singleNumber(self, nums: List[int]) -> int:
3        result = 0
4
5        for num in nums:
6            result = result ^ num
7
8        return result
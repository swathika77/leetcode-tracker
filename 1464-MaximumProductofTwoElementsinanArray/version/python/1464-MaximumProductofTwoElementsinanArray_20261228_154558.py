# Last updated: 28/12/2026, 15:45:58
1class Solution:
2    def maxProduct(self, nums: List[int]) -> int:
3        nums.sort()
4        n = len(nums)
5
6        return (nums[n-1] - 1) * (nums[n-2] - 1)
7
# Last updated: 28/12/2026, 14:02:27
1
2class Solution:
3    def maxProduct(self, nums: List[int]) -> int:
4        nums.sort()
5        n = len(nums)
6
7        return (nums[n-1] - 1) * (nums[n-2] - 1)
8
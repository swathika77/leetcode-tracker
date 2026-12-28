# Last updated: 28/12/2026, 12:04:40
1
2class Solution:
3    def rotate(self, nums: List[int], k: int) -> None:
4        n = len(nums)
5        k = k % n
6
7        nums[:] = nums[-k:] + nums[:-k]
8
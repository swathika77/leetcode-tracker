# Last updated: 28/12/2026, 16:17:32
1
2class Solution:
3    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
4
5        nums1[m:] = nums2
6        nums1.sort()
7
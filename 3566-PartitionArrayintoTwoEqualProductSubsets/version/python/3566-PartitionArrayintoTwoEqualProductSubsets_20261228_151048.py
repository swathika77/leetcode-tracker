# Last updated: 28/12/2026, 15:10:48
1
2from itertools import combinations
3
4class Solution:
5    def checkEqualPartitions(self, nums: List[int], target: int) -> bool:
6
7        n = len(nums)
8
9        for r in range(1, n):
10            for group in combinations(nums, r):
11
12                product = 1
13
14                for num in group:
15                    product *= num
16
17                if product == target:
18
19                    remaining = 1
20
21                    for num in nums:
22                        if num not in group:
23                            remaining *= num
24
25                    if remaining == target:
26                        return True
27
28        return False
29
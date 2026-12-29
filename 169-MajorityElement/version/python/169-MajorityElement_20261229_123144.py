# Last updated: 29/12/2026, 12:31:44
1class Solution:
2    def majorityElement(self, nums: list[int]) -> int:
3        count=0
4        candidate=0
5        for num in nums:
6            if count==0:
7                candidate=num
8            if num==candidate:
9                count+=1
10            else:
11                count-=1
12        return candidate
13        
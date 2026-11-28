class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        a = sorted(nums)
        b = a[-1] * a[-2]
        c = a[0] * a[1]
        return b - c
       
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        output = 0
        for i in range(len(nums)):
            cmin = nums[i]
            cmax = nums[i]
            for j in nums[i:]:
                cmin = min(cmin, j)
                cmax = max(cmax, j)
                output += cmax - cmin


        return output

        
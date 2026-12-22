class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        ans = [-1, -1]

        l, r = 0, len(nums) - 1
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                ans[0] = m
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1

        l, r = 0, len(nums) - 1
        while l <= r:
            m = (l + r) // 2
            if nums[m] == target:
                ans[1] = m
                l = m + 1
            elif nums[m] < target:
                l = m + 1
            else:
                r = m - 1

        return ans


class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # l=0
        # r=len(nums)-1
        # while l<=r:
        #     m=(l+r)//2
        #     if nums[m]<target:
        #         l=m+1
        #     elif nums[m]>target:
        #          r=m-1
        #     else:
        #         return m
        # return -1                 
        l=0
        r=len(nums)-1
        while l<r:
            m=(l+r)//2
            if nums[m]<target:
                l=m+1
            
            else:
                r=m
        return r if nums[r]==target else -1               
class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        
        ans=[-1]*len(nums1)

        for i,n in enumerate(nums1):
            v=nums2.index(n)
            print(i)
            for j in range(v,len(nums2)):
                if nums2[j]>n:
                    ans[i]=nums2[j]
                    break
        return ans            
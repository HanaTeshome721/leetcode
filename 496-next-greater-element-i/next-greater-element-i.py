class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res=[-1]*len(nums1)
        stack=[]
        nums1indx={n:i for i,n in enumerate(nums1)}
            
        for i in range(len(nums2)):
            cur=nums2[i]
            while stack and cur>stack[-1]:
                val=stack.pop()
                indx=nums1indx[val]
                res[indx]=cur
            if cur in nums1indx:
                stack.append(cur)
        return res              
        
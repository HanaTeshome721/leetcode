# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l=0
        r=n
        last=0
        while l<=r:
            m=(l+r)//2
            if isBadVersion(m):
                r=m-1
                last=m
            else:
                l=m+1 
        return last 


       
    #    l=0
    #    r=n
    #    while l<=r:
    #       m=(l+r)//2
    #       if isBadVersion(m):
    #          r=m-1
    #       else:
    #          l=m+1
    #    return l   

    #    l,r=0,n
    #    while l<r:
    #         m=(l+r)//2
    #         if isBadVersion(m):
    #             r=m
    #         else:
    #             l=m+1
    #    return l 
                   
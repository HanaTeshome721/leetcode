class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        l,r=max(weights) , sum(weights)
        res=r
        def capship(cap):
            ship , curcap=1,cap
            for w in weights:
                if curcap-w<0:
                    ship+=1
                    curcap=cap
                curcap-=w
            return ship<=days        

        while l<=r:
            cap=(l+r)//2
            if capship(cap):
                res=min(res,cap)
                r=cap-1
            else:
                l=cap+1
        return res            

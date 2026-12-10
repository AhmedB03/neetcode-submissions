class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)
        res = max(piles)

        def check(k):
            time = 0
            for x in piles:
                time += math.ceil(x/k)

            return time
        

        while l <= r:
            mid = (l+r) // 2

            if check(mid) > h:
                l = mid + 1
            elif check(mid) <= h:
                res = min(res,mid)
                r = mid - 1
        
        return res

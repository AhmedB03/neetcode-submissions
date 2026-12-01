class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        maxL = 0
        maxR = 0
        l,r = 0, len(height) - 1

        while l < r:
            maxL = max(maxL,height[l])
            maxR = max(maxR,height[r])
            if height[l] < height[r]:
                l += 1
                maxL = max(maxL,height[l])
                res += maxL - height[l]
            elif height[l] > height[r]:
                r -= 1
                maxR = max(maxR,height[r])
                res += maxR - height[r]
            else:
                l += 1
                maxL = max(maxL,height[l])
                res += maxL - height[l]
        
        return res


        
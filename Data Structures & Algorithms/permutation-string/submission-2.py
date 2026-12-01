class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len1 = len(s1)
        len2 = len(s2)
        if len1 > len2:
            return False
        
        check = Counter(s1)
        print(check)
        l = 0

        for r in range(len1,len2+1):
            print(Counter(s2[l:r]))
            if Counter(s2[l:r]) == check:
                return True
            l += 1

        return False
        
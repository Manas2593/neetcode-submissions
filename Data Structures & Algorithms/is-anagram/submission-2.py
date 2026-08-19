class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        check=[0]*26

        if (len(s)!=len(t)):
            return False

        for c in s:
            check[ord(c)-ord('a')]+=1

        for c in t:
            check[ord(c)-ord('a')]-=1

        for a in check:
            if a!= 0:
                return False

        return True

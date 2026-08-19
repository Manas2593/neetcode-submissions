class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans={}
        m=len(strs)

        for s in strs:
            check=[0]*26

            for c in s:
                check[ord(c)-ord('a')]+=1

            check=tuple(check)

            if check in ans:
                ans[check].append(s)
            else:
                ans[check] = [s]

        return list(ans.values())
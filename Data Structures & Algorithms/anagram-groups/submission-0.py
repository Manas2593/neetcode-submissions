class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # sorted

        wMap = {}

        for s in strs:
            s1 = "".join(sorted(s))
            if s1 in wMap:
                wMap[s1].append(s)
            else:
                wMap[s1] = [s]

        return list(wMap.values())
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # sorted

        wMap = {}

        for s in strs:
            freq=[0]*26
            for a in s:
                freq[ord(a)-ord('a')]+=1

            # freq created
            key = tuple(freq)
            if key in wMap:
                wMap[key].append(s)
            else:
                wMap[key] = [s]

        return list(wMap.values())
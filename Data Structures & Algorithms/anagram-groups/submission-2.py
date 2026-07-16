class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        w=defaultdict(list)

        for s in strs:
            freq = [0]*26
            for c in s:
                freq[ord(c)-ord('a')]+=1

            key=tuple(freq)

            w[key].append(s)

        return list(w.values())           
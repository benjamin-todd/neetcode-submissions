class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        for s in strs:
            l = [0] * 26
            for i in s:
                l[ord(i)-ord('a')] += 1
            l = tuple(l)
            if l not in d:
                d[l] = []
            d[l].append(s)
        
        res = []
        for key in d:
            res.append(d[key])
        
        return res
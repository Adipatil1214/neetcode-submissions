class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        seen = set()
        d = {}
        if len(strs) ==1:
            return [[strs[0]]]

        for s in range(len(strs)):
            sortedword = "".join(sorted(strs[s]))
            if sortedword not in d:
                d[sortedword] = [strs[s]]
            else:
                d[sortedword].append(strs[s])
            
        
        
        result = list(d.values())
        return result
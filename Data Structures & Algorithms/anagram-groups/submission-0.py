class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        numAna = {}
        
        for i in range(len(strs)):
            x = "".join(sorted(strs[i]))
            if x in numAna:
                numAna[x].append(strs[i])
            else:
                numAna[x] = [(strs[i])]

        return list(numAna.values())       

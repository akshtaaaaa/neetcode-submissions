from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        maind={}
        
        for word in strs:
            sort="".join(sorted(word))
            if sort in maind:
                maind[sort].append(word)
            else:
                maind[sort]=[word]

        # print(maind)

        return [i for i in maind.values()]

        
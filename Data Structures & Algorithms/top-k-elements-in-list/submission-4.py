from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        nums_dict=Counter(nums)
        # print(nums_dict)
        bucket = [[] for _ in range(len(nums)+1)]

        for key,v in nums_dict.items():
            bucket[v].append(key)

        # print(bucket)
        final=[]

        for i in bucket[::-1]:
            if i!=[]:
                final.extend(i)
        # print(final)
        re=[]
        for i in range(k):
            re.append(final[i])

        return re

        





        

    

        
        
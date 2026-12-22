class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset=set(nums)
        starts={}
        for n in numset:
            if n-1 not in numset:
                starts[n]=1
        # print(starts)

        longest=0
        for i in starts.keys():
            num=i+1
            while num in numset:
                starts[i]+=1
                num+=1
            longest= max(starts[i], longest)
        # print(starts)
        return longest
        
            

            

            
        


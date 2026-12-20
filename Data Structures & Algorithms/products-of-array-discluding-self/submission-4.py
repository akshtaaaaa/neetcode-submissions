class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        products=[1]*len(nums)
        prefix=[1] * len(nums)
        product=1
        for i in range(1,len(nums)):
            product*=nums[i-1]
            prefix[i]=product
        # print(prefix)
        
        suffix=[1]* len(nums)
        product=1
        reverse=list(reversed(nums))
        for i in range(1,len(nums)):
            product*=reverse[i-1]
            suffix[i]=product
        # print(suffix)

        
        for idx,(pre,suf) in enumerate(zip(prefix,reversed(suffix))):
            
            products[idx]=pre*suf

        return products
            
            
        
        
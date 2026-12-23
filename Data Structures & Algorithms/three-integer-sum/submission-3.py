class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets=[]
        nums.sort()
        for i in range(len(nums)-1):
            left=i+1
            right=len(nums)-1
            # print(nums[i], sep=" ")
            while left<right:
                # print(nums[left]," ", nums[right])
                s=nums[i]+nums[left]+nums[right]
                if  s== 0:
                    triplet=[nums[i],nums[left],nums[right]]
                    if triplet not in triplets:
                        triplets.append(triplet)
                    left+=1
                    right-=1
                elif s>0:
                    right-=1
                elif s<0:
                    left+=1
                # left+=1

                # right-=1
        return triplets
                

            
            
        

        
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        left=0
        right=len(numbers)-1

        while left<right:
            intermediateSum=numbers[left]+numbers[right]
            if intermediateSum == target:
                return [left+1,right+1]
            elif intermediateSum > target:
                right-=1
            elif intermediateSum < target:
                left+=1
            # el
        
                
        
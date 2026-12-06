class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        number = {}
        
        for i in range(len(nums)):
            answer = target - nums[i]

            if answer in number:
                return [number[answer], i]
            
            number[nums[i]] = i
        return []

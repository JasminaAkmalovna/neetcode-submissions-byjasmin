class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict_num = {}
        for idx, num in enumerate(nums):
            difference = target - nums[idx]
            if difference in dict_num:
                return [dict_num[difference], idx]
            else:
                dict_num[num] = idx
                
        
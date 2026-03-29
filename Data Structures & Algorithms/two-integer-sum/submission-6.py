class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        values = {nums[0]: 0}
        for i in  range(1, len(nums)):
            temp_value = target - nums[i]
            if temp_value in values.keys() and values[temp_value] != i:
                return[values[temp_value], i]
            else:
                values[nums[i]] = i
        print(values)
            
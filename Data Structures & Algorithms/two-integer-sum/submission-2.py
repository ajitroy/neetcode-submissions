class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        #first check the length must be more than 1 

        if(len(nums)) < 2:
            return None
        
        num_dict = {}
        for i, num in enumerate(nums):

            reminder_num = target - num

            if reminder_num in num_dict:
                return [ num_dict[reminder_num],i]
            else:
                num_dict[num] = i

        

        
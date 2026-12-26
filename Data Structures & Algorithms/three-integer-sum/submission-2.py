from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()  # Sorting helps in using two-pointer approach
        res = set()  # Use a set to avoid duplicate triplets

        for i in range(len(nums) - 2):  # Iterate till len(nums) - 2
            if i > 0 and nums[i] == nums[i - 1]:  # Skip duplicate numbers
                continue

            a = nums[i]
            left, right = i + 1, len(nums) - 1

            while left < right:
                total = a + nums[left] + nums[right]
                
                if total == 0:
                    res.add((a, nums[left], nums[right]))  # Store as a tuple
                    left += 1
                    right -= 1

                    # Skip duplicates for left and right pointers
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

                elif total > 0:
                    right -= 1
                else:
                    left += 1

        return list(map(list, res))  # Convert set of tuples back to list of lists

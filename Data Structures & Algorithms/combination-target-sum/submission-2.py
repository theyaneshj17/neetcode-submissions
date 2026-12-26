class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        

        result=[]

        def backtrack(start, current, ans):

            if ans > target:

                return
            
            if ans == target:

                result.append(list(current))

            for i in range(start, len(nums)):

                current.append(nums[i])

                ans+=nums[i]

                backtrack(i, current, ans)

                ele=current.pop()

                ans-=ele

        backtrack(0,[], 0)

        return result
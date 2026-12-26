class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:

        candidates.sort()

        result=[]

        def backtrack(start, current, ans):

            if ans > target:
                return

            if ans == target:
                result.append(list(current))
                return

            for i in range(start, len(candidates)):

                if i>start and candidates[i]==candidates[i-1]:
                    continue

                current.append(candidates[i])
                ans+=candidates[i]
                backtrack(i+1, current, ans)
                ele = current.pop()
                ans-=ele

        backtrack(0, [], 0)

        return result
        
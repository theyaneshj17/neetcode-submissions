class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        
        result = []

        def backtrack(start, current, ans):

            if ans > target:
                return
            
            if ans == target:
                result.append(list(current))
                return                          # ← fix 2: stop after saving

            for i in range(start, len(candidates)):

                current.append(candidates[i])
                ans += candidates[i]

                backtrack(i, current, ans)      # ← fix 1: i not i+1 (reuse same element)

                ele = current.pop()
                ans -= ele

        backtrack(0, [], 0)
        return result
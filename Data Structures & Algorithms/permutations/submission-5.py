class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        pick = [False] * len(nums)

        def backtracking(subset, picked):
            if len(subset) == len(nums):
                res.append(subset.copy())
                return
            
            for i, pick in enumerate(picked):
                if not pick:
                    subset.append(nums[i])
                    picked[i] = True
                    backtracking(subset, picked)
                    picked[i] = False
                    subset.pop()
        backtracking([], pick)
        return res
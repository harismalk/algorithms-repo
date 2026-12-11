class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        subset = []

        def backtracking(i, curr):
            nonlocal res, subset

            if curr > target or i >= len(nums):
                return
            if curr == target:
                res.append(subset.copy())
                return
            
            subset.append(nums[i])
            backtracking(i, curr+nums[i])

            subset.pop()
            backtracking(i+1, curr)
        
        backtracking(0,0)
        return res

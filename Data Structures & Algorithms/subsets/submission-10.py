class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        n = len(nums)

        def backtracking(i, subset):
            nonlocal res
            if i == len(nums):
                return

            subset.append(nums[i])
            res.append(subset.copy())
            backtracking(i+1, subset)

            subset.pop()
            backtracking(i+1, subset)
         
        backtracking(0, [])
        return res
            
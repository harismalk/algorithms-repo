class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res, subset = [], []

        def backtracking(i, curr):
            if curr == target:
                res.append(subset.copy())
                return
            if i >= len(candidates) or curr > target:
                return

            subset.append(candidates[i])
            backtracking(i + 1, curr + candidates[i])
            subset.pop()

            i += 1
            while i < len(candidates) and candidates[i] == candidates[i - 1]:
                i += 1
            backtracking(i, curr)

        backtracking(0, 0)
        return res
class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res = []
        subset = []

        def backtracking(i):
            if len(subset) == k:
                res.append(subset.copy())
                return
            if i > n:
                return
            
            subset.append(i)
            backtracking(i+1)
            subset.pop()
            backtracking(i+1)
        
        backtracking(1)
        return res
            

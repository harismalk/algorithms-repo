class UnionFind:
    def __init__(self, n):
        self.root = [i for i in range(n)]
        self.rank = [1] * (n)
        
    def find(self, x):
        if self.root[x] == x:
            return x
        self.root[x] = self.find(self.root[x])
        return self.root[x]
        
    def union(self, x, y):
        rootX, rootY = self.find(x), self.find(y)
        if rootX == rootY:
            return True
        if self.rank[rootX] > self.rank[rootY]:
            self.root[rootY] = rootX
        elif self.rank[rootY] > self.rank[rootX]:
            self.root[rootX] = rootY
        else:
            self.root[rootY] = rootX
            self.rank[rootX] +=1
        return True

class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])
        uf = UnionFind(ROWS*COLS)
        edges = []

        for r in range(ROWS):
            for c in range(COLS):
                if r + 1 < ROWS:
                    edges.append([abs(heights[r][c]-heights[r+1][c]), (r * COLS +c), ((r+1) * COLS + c)])
                if c + 1 < COLS:
                    edges.append([abs(heights[r][c]-heights[r][c+1]), (r * COLS +c), ((r) * COLS + c+1)])
        
        edges.sort()
        for effort, u, v in edges:
            uf.union(u, v)
            if uf.find(0) == uf.find(ROWS*COLS-1):
                return effort
        return 0









        
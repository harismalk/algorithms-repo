class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [[1,0],[0,1],[-1,0],[0,-1]]
        visited = set()

        minHeap = [[0,0,0]]
        heapq.heapify(minHeap)

        while minHeap:
            effort, r, c = heapq.heappop(minHeap)
            if (r,c) in visited:
                continue
            if r == ROWS-1 and c == COLS-1:
                return effort
            visited.add((r,c))
            
            for dr, dc in directions:
                neiR, neiC = dr+r, dc+c
                if neiR not in range(ROWS) or neiC not in range(COLS):
                    continue
                heapq.heappush(minHeap, [max(effort,(abs(heights[r][c]-heights[neiR][neiC]))), neiR, neiC])
        
        return 0

            

        
class Solution(object):
    def findFarmland(self, land):
        m, n = len(land), len(land[0])
        ans = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:
                    stack = [(i, j)]
                    land[i][j] = 0

                    max_r = i
                    max_c = j

                    while stack:
                        r, c = stack.pop()

                        max_r = max(max_r, r)
                        max_c = max(max_c, c)

                        for dr, dc in [(1, 0), (-1, 0),
                                       (0, 1), (0, -1)]:

                            nr = r + dr
                            nc = c + dc

                            if (0 <= nr < m and
                                0 <= nc < n and
                                land[nr][nc] == 1):

                                land[nr][nc] = 0
                                stack.append((nr, nc))

                    ans.append([i, j, max_r, max_c])

        return ans

        
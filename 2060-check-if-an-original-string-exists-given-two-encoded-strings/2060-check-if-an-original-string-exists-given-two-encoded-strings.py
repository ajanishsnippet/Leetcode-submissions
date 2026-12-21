class Solution(object):
    def possiblyEquals(self, s1, s2):
        

        n, m = len(s1), len(s2)

        offset = 1000
        seen = [
            [bytearray(2001) for _ in range(m + 1)]
            for _ in range(n + 1)
        ]

        def dfs(i, j, diff):
            if seen[i][j][diff + offset]:
                return False

            seen[i][j][diff + offset] = 1

            if i == n and j == m:
                return diff == 0

            # Both are letters
            if (diff == 0 and i < n and j < m
                    and s1[i].islower() and s2[j].islower()):

                if s1[i] != s2[j]:
                    return False

                return dfs(i + 1, j + 1, 0)

            # Process s1 when s1 is behind or equal
            if diff <= 0 and i < n:
                if '0' <= s1[i] <= '9':
                    num = 0

                    for k in range(i, min(i + 3, n)):
                        if not ('0' <= s1[k] <= '9'):
                            break

                        num = num * 10 + ord(s1[k]) - 48

                        if dfs(k + 1, j, diff + num):
                            return True

                elif diff < 0:
                    if dfs(i + 1, j, diff + 1):
                        return True

            # Process s2 when s2 is behind or equal
            if diff >= 0 and j < m:
                if '0' <= s2[j] <= '9':
                    num = 0

                    for k in range(j, min(j + 3, m)):
                        if not ('0' <= s2[k] <= '9'):
                            break

                        num = num * 10 + ord(s2[k]) - 48

                        if dfs(i, k + 1, diff - num):
                            return True

                elif diff > 0:
                    if dfs(i, j + 1, diff - 1):
                        return True

            return False

        return dfs(0, 0, 0)

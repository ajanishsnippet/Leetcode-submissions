class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * n

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                if r + 1 < n:
                    diff[r + 1] -= 1

        ans = 0
        cover = 0
        cnt = 0

        for x in diff:
            cover += x

            if cover == 0:
                cnt += 1
            else:
                ans += (cnt + 2) // 3
                cnt = 0

        ans += (cnt + 2) // 3

        return ans
class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        prefix = [0] * (n + 1)
        suffix = [0] * (n + 1)

        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + cost[i]

        dp = [0] * (n + 1)

        for i in range(n - 1, -1, -1):
            ans = float('inf')

            for j in range(i, n):
                segment_cost = (
                    prefix[j + 1] * (suffix[i] - suffix[j + 1])
                    + k * suffix[i]
                    + dp[j + 1]
                )

                ans = min(ans, segment_cost)

            dp[i] = ans

        return dp[0]
        
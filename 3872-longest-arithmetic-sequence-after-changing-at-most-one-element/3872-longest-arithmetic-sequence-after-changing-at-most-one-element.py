class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)

        d = [0] * n
        for i in range(1, n):
            d[i] = nums[i] - nums[i - 1]

        left = [2] * n
        right = [2] * n

        left[0] = 1
        right[n - 1] = 1

        for i in range(2, n):
            if d[i] == d[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if d[i + 1] == d[i + 2]:
                right[i] = right[i + 1] + 1

        ans = max(left[n - 2], right[1]) + 1

        for i in range(1, n - 1):
            diff, rem = divmod(nums[i + 1] - nums[i - 1], 2)

            cur = max(left[i - 1], right[i + 1]) + 1

            if rem == 0:
                a = 1
                b = 1

                if i > 1 and d[i - 1] == diff:
                    a = left[i - 1]

                if i + 2 < n and d[i + 2] == diff:
                    b = right[i + 1]

                cur = max(cur, a + b + 1)

            ans = max(ans, cur)

        return ans

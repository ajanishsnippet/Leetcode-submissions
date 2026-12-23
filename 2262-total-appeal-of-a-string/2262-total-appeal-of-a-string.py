class Solution(object):
    def appealSum(self, s):
        last = [-1] * 26
        total = 0
        curr = 0
        ans = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')

            curr += i - last[idx]
            ans += curr

            last[idx] = i

        return ans

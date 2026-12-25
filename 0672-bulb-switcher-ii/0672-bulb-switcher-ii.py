class Solution(object):
    def flipLights(self, n, presses):
        if presses == 0:
            return 1

        n = min(n, 6)
        states = set()

        for mask in range(16):
            bits = bin(mask).count('1')

            if bits > presses or (presses - bits) % 2 != 0:
                continue

            bulbs = [1] * n

            for i in range(n):
                if mask & 1:
                    bulbs[i] ^= 1
                if mask & 2 and i % 2 == 0:
                    bulbs[i] ^= 1
                if mask & 4 and i % 2 == 1:
                    bulbs[i] ^= 1
                if mask & 8 and i % 3 == 0:
                    bulbs[i] ^= 1

            states.add(tuple(bulbs))

        return len(states)
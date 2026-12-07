class Solution:
    def grayCode(self, n: int) -> list[int]:
        res = [0]
        for bit in range(n):
            add_val = 1 << bit
            for i in range(len(res) - 1, -1, -1):
                res.append(res[i] | add_val)
        return res
        
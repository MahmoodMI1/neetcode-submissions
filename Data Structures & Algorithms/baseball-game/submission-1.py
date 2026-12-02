class Solution:
    def calPoints(self, operations: List[str]) -> int:
        r = []

        for p in operations:
            if p == "D":
                r.append(r[-1] * 2)
            elif p == "C":
                r.pop()
            elif p == "+":
                s = r[-1] + r[-2]
                r.append(s)
            else:
                r.append(int(p))
        return sum(r)
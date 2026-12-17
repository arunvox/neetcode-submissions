class Solution:
    def calPoints(self, operations: List[str]) -> int:
        score = []
        ops = {'+','D','C'}
        ans = 0

        for i in operations:
            if i in ops :
                if i == '+':
                    resu = score[-1]+score[-2]
                    score.append(resu)
                elif i == 'D':
                    resu = 2*score[-1]
                    score.append(resu)
                else:
                    score.pop()
            else:
                score.append(int(i))

        while (score):
            ans += int(score.pop())

        return ans
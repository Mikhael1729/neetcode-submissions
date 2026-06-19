"""
 0  1  2  3  4  5  6
[30,38,30,36,35,40,28]
[1, 4, 1, 2, 1, 0, 0]

[40, 28]

R [1, -1, 1, -1, 1, -1, -1]
S [1, 3, 5, 6] 
"""
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        T = temperatures 

        if len(T) == 0:
            return []

        R = [-1] * len(T)
        S = [0]

        for i in range(1, len(T)):
            while len(S) > 0 and T[i] > T[S[-1]]:
                s = S.pop()
                R[s] = i - s

            S.append(i)

        for s in S:
            R[s] = 0
                
        return R


       
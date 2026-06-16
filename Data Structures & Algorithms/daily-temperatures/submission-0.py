"""
Visualization

I: [30,38,30,36,35,40,28]
O: [1, 4, 1, 2, 1, 0, 0]
"""

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        T = temperatures
        R = [None] * len(T)
    
        for c in range(0, len(T)):
            d = 0 # Number of colder days

            for n in range(c + 1, len(T)):
                d -= 1

                if T[n] > T[c]: d *= -1; break

            R[c] = max(d, 0)
        
        return R


       
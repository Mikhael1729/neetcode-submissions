# Returns the number of steps to arrive at target t
def h(t, L, i):
    p, s = L[i][0], L[i][1]
    return (t - p) / s
        

class Solution:
    def carFleet(self, t: int, P: List[int], S: List[int]) -> int:
        L = [(p, s) for p, s in sorted(zip(P, S))]
        C = []

        for i in range(len(P) - 1, -1, -1):
            if len(C) == 0:
                C.append(i)
                continue
            
            if h(t, L, i) <= h(t, L, C[-1]):
                continue

            C.append(i)

        return len(C)
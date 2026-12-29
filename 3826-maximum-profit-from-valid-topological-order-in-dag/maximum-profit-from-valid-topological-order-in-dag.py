class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        # Step 1: for every node, a bitmask of the nodes that must come before it
        need = [0] * n
        for u, v in edges:
            need[v] |= 1 << u
        # Step 2: best[mask] = top profit when exactly the set "mask" fills the first positions
        best = [-1] * (1 << n)
        best[0] = 0
        for mask in range(1 << n):
            if best[mask] < 0:
                continue
            # Step 3: the next node takes this position
            pos = bin(mask).count("1") + 1
            for v in range(n):
                # Step 4: v must be unused and have all its parents already placed
                if not mask >> v & 1 and need[v] & mask == need[v]:
                    nxt = mask | 1 << v
                    value = best[mask] + score[v] * pos
                    if value > best[nxt]:
                        best[nxt] = value
        # Step 5: every node placed
        return best[-1]
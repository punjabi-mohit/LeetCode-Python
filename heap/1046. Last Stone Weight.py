"""
LC 1046. Last Stone Weight (Easy)
https://leetcode.com/problems/last-stone-weight/

Concepts required
-----------------
- Heap / priority queue (Python heapq)
- Max-heap: heapify_max / heappop_max / heappush_max (Python 3.14+),
  or a min-heap of negated values on older Python
- Simulation: repeat "take the two largest" until at most one is left

Quick revision
--------------
- Need the two heaviest stones again and again -> max-heap.
- Each round: pop twice (y = heaviest, x = second heaviest).
  If y != x, push back y - x. If equal, both are destroyed.
- Loop while len(stones) > 1 (each round needs TWO stones).
- Return stones[0] if any stone is left, else 0.
- Time O(n log n), space O(1) extra (heapify in place).
- Trace [2,7,4,1,8,1]: 8,7->1 | 4,2->2 | 2,1->1 | 1,1->gone | answer 1
- Trace [2,2]: 2,2 -> both gone -> stones = [] -> answer 0

History
-------
- 2026-11-15: first solved
- 2026-12-21: revised

Bugs I faced
------------
2026-11-15
- while len(stones) instead of while len(stones) > 1 -> second pop on an
  empty heap -> IndexError
- return line flipped (should be: return stones[0] if stones else 0)
- assumed stones[1] is the 2nd largest after heapify_max (not guaranteed:
  it could be stones[2]); remove() breaks the heap -> pop twice instead

2026-12-21 (revision)
- return stones[0] crashed when all stones were destroyed, e.g. [2, 2]
  -> IndexError; fixed with "if stones else 0"
- elif stones != stone2 compared the LIST to an int (always True);
  meant stone1 != stone2, or just else
- unreachable inner "if len(stones) <= 1: return stones" (returned a list)
- called heapify_max again after every pop/push -> O(n) per round,
  O(n^2) total; heappop_max / heappush_max already keep the heap valid
- abs() not needed: stone1 is popped first, so stone1 >= stone2
- left print() calls in the submission
"""
import heapq


class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        heapq.heapify_max(stones)              # O(n), once
        while len(stones) > 1:
            stone1 = heapq.heappop_max(stones) # heaviest
            stone2 = heapq.heappop_max(stones) # 2nd heaviest
            if stone1 != stone2:
                heapq.heappush_max(stones, stone1 - stone2)
        return stones[0] if stones else 0


class SolutionNegated:
    """Same idea for Python < 3.14: min-heap of negated weights."""

    def lastStoneWeight(self, stones: list[int]) -> int:
        h = [-s for s in stones]
        heapq.heapify(h)
        while len(h) > 1:
            y = -heapq.heappop(h)
            x = -heapq.heappop(h)
            if y != x:
                heapq.heappush(h, -(y - x))
        return -h[0] if h else 0


if __name__ == "__main__":
    sols = [SolutionNegated()]
    if hasattr(heapq, "heapify_max"):          # Python 3.14+
        sols.append(Solution())
    for sol in sols:
        assert sol.lastStoneWeight([2, 7, 4, 1, 8, 1]) == 1
        assert sol.lastStoneWeight([2, 2]) == 0
        assert sol.lastStoneWeight([1]) == 1
    print("all tests passed")

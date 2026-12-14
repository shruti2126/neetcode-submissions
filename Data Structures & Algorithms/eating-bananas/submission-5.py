class Solution:

    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        l = 1
        r = piles[len(piles) - 1]
        ans = r
        while l <= r:
            k = l + (r - l) // 2
            sum_hrs = sum(math.ceil(n / k) for n in piles)
            if sum_hrs <= h:
                ans = k
                r = k - 1
            else:
                l = k + 1
        return ans
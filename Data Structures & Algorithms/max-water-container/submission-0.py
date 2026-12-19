class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l = 0
        r = len(heights) - 1
        a = heights
        maxi = -1
        while l < r:

            curr = (r - l) * min(a[l], a[r])
            maxi = max(curr, maxi)

            if a[l] < a[r]:
                l += 1
            else:
                r -= 1
        
        return maxi
            
        
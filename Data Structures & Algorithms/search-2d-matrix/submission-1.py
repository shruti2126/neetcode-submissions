class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        therow = 0 
        m, n = len(matrix), len(matrix[0])
        for row in range(m):
            if matrix[row][n-1] >= target:
                therow = row
                break
        arr = matrix[therow]
        print("the selected row = ", therow)
        l, r = 0, n - 1
        while l <= r:
            
            mid = (r + l)//2
            if arr[mid] == target: 
                return True
            elif arr[mid] < target:
                l = mid + 1
            else:
                r = mid - 1
                print(f"l = {l} and r = {r}")
        return False
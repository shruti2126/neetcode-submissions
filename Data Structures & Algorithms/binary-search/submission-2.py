class Solution:
    def search(self, nums: List[int], target: int) -> int:
        mid = int(len(nums) / 2)
        print(mid)
        if nums[mid] == target: return mid
        elif nums[mid] > target:
            return self.search_helper(0, mid-1, target, nums) 
        else:
            return self.search_helper(mid+1, len(nums) - 1, target, nums)

    def search_helper(self, l: int, r: int, target: int, nums: List[int]):
        if r < 0 or l > len(nums) - 1:
            return -1
        if l == r and nums[l] != target:
            return -1
        
        mid = l + int((r - l + 1)/2)
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            return self.search_helper(mid+1, r, target, nums)
        return self.search_helper(l, mid-1, target, nums)

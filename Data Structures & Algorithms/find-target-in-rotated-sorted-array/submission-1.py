class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] < nums[-1]:
                right = mid
            else:
                left = mid + 1

        pivot = right
        if target < nums[-1]:
            left, right = pivot, len(nums) - 1
        elif target > nums[-1]:
            left, right = 0, pivot - 1
        else:
            return len(nums) - 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid
                
        if nums[right] != target:
            return -1
        else:
            return right
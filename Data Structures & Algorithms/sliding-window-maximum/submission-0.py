# Time complexity: O(n)
# Space complexity: O(n)

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        output = []
        left = right = 0
        indices = deque()

        while right < len(nums):
            while indices and nums[indices[-1]] < nums[right]:
                indices.pop()

            indices.append(right)

            if left > indices[0]:
                indices.popleft()

            if right + 1 >= k:
                output.append(nums[indices[0]])
                left += 1

            right += 1
        
        return output
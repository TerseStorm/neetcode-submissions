class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # binary search but with extra steps:
            # We go to the right if:
                # the target is less than the midpoint BUT also less than left (shifted)
                # the target is greater than the midpoint AND greater than the left (normal)
            # We go to the left if:
                # the target is greater than the midpoint and greater than the right
                # the target is less than the midpoint and less than the right
        index = -1
        left = 0
        right = len(nums) - 1
        while left <= right:
            midpoint = (left + right) // 2
            if nums[midpoint] == target:
                return midpoint
            elif nums[left] == target:
                return left
            elif nums[right] == target:
                return right
            elif (target < nums[midpoint] and target < nums[left] and nums[midpoint] > nums[right]) or (target > nums[midpoint] and target < nums[right] and nums[midpoint] < nums[right]) or (target > nums[midpoint] and target > nums[right] and nums[midpoint] > nums[right]):
                left = midpoint + 1
            else:
                right = midpoint - 1
        return -1
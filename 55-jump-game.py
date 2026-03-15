class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Set a max step to store the farest destination that can reach currently
        max_step = 0
        for i, e in enumerate(nums):
            # If can't reach current index, then can't reach the end for sure
            if i > max_step:
                return False
            max_step = max(max_step, i + e)
        return True
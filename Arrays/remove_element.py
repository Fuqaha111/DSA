class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for i in nums:
            if i != val:
                nums[k] = i
                k += 1
        return k


sol = Solution()

print(sol.removeElement([3,2,2,3], 3))
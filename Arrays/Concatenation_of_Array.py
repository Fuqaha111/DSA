class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        
        ans = []
        for i in range(2):
            for n in nums:
                ans.append(n)
        return ans
    

sol = Solution()

print(sol.getConcatenation([2, 3, 4, 5, 7]))
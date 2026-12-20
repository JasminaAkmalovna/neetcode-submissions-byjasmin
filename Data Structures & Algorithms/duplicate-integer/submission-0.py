class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = []
        duplicate = False
        for num in nums:
            if num in seen:
                duplicate = True
            seen.append(num)
        return duplicate

        
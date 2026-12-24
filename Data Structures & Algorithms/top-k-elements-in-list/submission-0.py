class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1. Count frequencies
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        # 2. Put numbers into buckets where index == frequency
        n = len(nums)
        buckets: list[list[int]] = [[] for _ in range(n + 1)]
        for num, freq in counts.items():
            buckets[freq].append(num)

        # 3. Collect from the highest frequency down to 1
        result = []
        for freq in range(n, 0, -1):
            for num in buckets[freq]:
                result.append(num)
                if len(result) == k:
                    return result

        return result
            
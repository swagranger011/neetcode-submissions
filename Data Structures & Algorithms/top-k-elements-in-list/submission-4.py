class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        nums = sorted(nums)

        for num in nums:
            count[num] = 1 + count.get(num,0)
        
        klist = []
        for num, cunt in count.items():
            klist.append([cunt, num])
        klist.sort()

        result = []
        while len(result) < k:
            result.append(klist.pop()[1])

        return result

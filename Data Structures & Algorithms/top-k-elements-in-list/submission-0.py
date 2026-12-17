class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1
        sortedCount = dict(sorted(count.items(), key=lambda item: item[1], reverse=True))
        return list(sortedCount)[:k]

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_map = {}
        for num in nums:
            if num in count_map:
                count_map[num] += 1
            else:
                count_map[num] = 1
        
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, count in count_map.items():
            buckets[count].append(num)
        
        result = []
        for count in range(len(nums), -1, -1):
            for num in buckets[count]:
                result.append(num)
                if len(result) == k:
                    return result
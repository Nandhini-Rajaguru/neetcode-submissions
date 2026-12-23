class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        time -> O(n)
        space -> O(n)
        """
        seen = {}
        for i, num in enumerate(numbers):
            if target - num in seen:
                return [seen[target - num] + 1, i + 1]
            seen[num] = i
        return [-1, -1]

    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        """
        time -> O(n)
        space -> O(1)
        """
        left, right = 0, len(numbers) - 1
        while left < right:
            total = numbers[left] + numbers[right]
            if total == target:
                return [left + 1, right + 1]
            elif total < target:
                left += 1
            else:
                right -= 1
        return [-1, -1]

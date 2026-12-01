class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        numSet = set(nums)
        longest = 0
        length = 0

        for num in numSet:
            if num - 1 in numSet:
                continue
            else:
                while num + length in numSet:
                    length += 1

                longest = max(longest, length)
                length = 0

        return longest
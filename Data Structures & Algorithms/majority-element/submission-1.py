class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count = {}
        n=len(nums)
        for num in nums:
            if num in count:
                count[num] += 1
            else:
                count[num] = 1

        for num in count:
            if count[num] > n// 2:
                return num

           
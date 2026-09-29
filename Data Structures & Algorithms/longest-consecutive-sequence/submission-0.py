class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        di = Counter(nums)
        for num in di:
            if num-1 not in di:
                x = num
                temp = 1
                while x + 1 in di:
                    x += 1
                    temp += 1
                res = max(res, temp)
                
        return res
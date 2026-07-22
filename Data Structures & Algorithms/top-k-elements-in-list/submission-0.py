class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        for i in range(len(nums)):
            if nums[i] in count:
                count[nums[i]] += 1
            else:
                count[nums[i]] = 1

        sorted_items = sorted(count.items(), key=lambda item: item[1], reverse=True)
        topk = []
        for i in range(k):
            topk.append(sorted_items[i][0])
        return topk

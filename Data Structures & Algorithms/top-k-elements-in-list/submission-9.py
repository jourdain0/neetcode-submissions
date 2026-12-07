class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Create a dictionary to hold the frequencies of the numbers.
        # Create buckets from 0 to len(nums) to put the numbers in
        # based on their frequencies. Traverse these buckets from
        # the end to the beginning, adding k elements to our output

        freqs = {}
        buckets = [[] for i in range(len(nums) + 1)]

        for num in nums:
            freqs[num] = 1 + freqs.get(num, 0)
        
        for num, freq in freqs.items():
            buckets[freq].append(num)
        
        res = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res
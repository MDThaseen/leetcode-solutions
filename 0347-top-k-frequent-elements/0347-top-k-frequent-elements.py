class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count = {}  #hash map to count accourences
        freq = [ [] for i in range(len(nums) + 1)]   #array to count the frequenct index are the frequency

        for n in nums:
            count[n] = 1+count.get(n,0)  # if n dont exist then put defaukt value as 0
        
        for n,c in count.items():  # n = value c= count
            freq[c].append(n)    # append the value 

        res = []
        for i in range(len(freq) -1,0,-1):    #deenfing from last element go till 0 and decrement by 1 
            for n in freq[i]:
                res.append(n)
                if len(res) ==k:
                    return res
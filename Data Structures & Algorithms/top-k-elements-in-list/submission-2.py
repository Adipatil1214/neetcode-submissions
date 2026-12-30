class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = Counter(nums)
        top_keys = heapq.nlargest(k, d, key=d.get)
        return top_keys

        # max = 0
        # result = []
        # while k>0:
        #     last_key, last_value = d.popitem()
        #     if (last_value > max):
        #         result.append(last_key)
        #         k-=1
                



        # return result



        
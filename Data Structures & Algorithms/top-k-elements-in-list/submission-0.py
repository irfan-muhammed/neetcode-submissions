class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap={}
        result=[]
        for i in nums:
            hashmap[i]= 1+ hashmap.get(i,0)
        arr=[]
        for x in hashmap:
            arr.append([x,hashmap[x]])
        arr.sort(key=lambda x:x[1], reverse= True)
        for i in range(k):
            result.append(arr[i][0])
        return result


        
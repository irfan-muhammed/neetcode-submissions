class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap={}
        for words in strs:
            arr=[0]*26
            for letter in words:
                ind = ord(letter)-ord("a")
                arr[ind]+=1
            if tuple(arr) in hashmap:
                hashmap[(tuple(arr))].append(words)
            else:
                hashmap[(tuple(arr))]=[words]

        return list(hashmap.values())



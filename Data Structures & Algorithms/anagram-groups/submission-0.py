class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = {}
        for word in strs:
            char_arr = [0]*26
            for ch in word:
                char_arr[ord(ch) - 97]+=1
            
            unique_key = "#".join(map(str, char_arr))
            if unique_key in result:
                result[unique_key].append(word)
            else:
                result[unique_key] = [word]
        
        return list(result.values())

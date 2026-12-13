class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            char_arr = [0]*26
            for i in range(len(word)):
                char_arr[ord(word[i]) - 97]+=1
            
            key = "#".join(map(str, char_arr))
            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]
        
        return list(groups.values())
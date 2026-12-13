class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        
        char_arr = [0]*26
        for i in range(len(s)):
            char_arr[ord(s[i]) - 97] +=1
            char_arr[ord(t[i]) - 97] -=1
        
        return all(i==0 for i in char_arr)

        
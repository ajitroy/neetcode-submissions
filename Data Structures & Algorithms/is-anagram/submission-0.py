class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        #length must match 
        if len(s) != len(t):
            return False

        s_char_dict = {}    

        for char in s:
            if char  not in s_char_dict:
                s_char_dict[char] = 1
            else:
                s_char_dict[char] = s_char_dict[char] + 1

        t_char_dict = {}
        for char in t:
            if char  not in t_char_dict:
                 t_char_dict[char] = 1
            else:
                t_char_dict[char] = t_char_dict[char] + 1
        

        print(s_char_dict)
        print(t_char_dict)

        if len(s_char_dict) != len(t_char_dict):
            return False
        
        for key in s_char_dict.keys():

            if key not in t_char_dict:
                return False
            if(s_char_dict[key] != t_char_dict[key]):
                return False

        return True        
        


        
class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        result =''
        for i in range(len(s)):
            if i%2 == 0:
                result+=s[i]
            else:
                count = int(s[i])
                char = chr(ord(s[i-1])+count)
                result+=char
        return result
class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        def IPv4(s):
            try: return str(int(s))==s and 0<=int(s)<=255
            except: return False
        
        def IPv6(s):
            try: return 1<=len(s)<=4 and all( c in "1234567890ABCDEFabcdef" for c in s)
            except: return False
        
        if queryIP.count(".")==3 and all( IPv4(i) for i in queryIP.split(".")):
            return "IPv4"
        
        if queryIP.count(":")==7 and all( IPv6(i) for i in queryIP.split(":")):
            return "IPv6"
        
        return "Neither"
        
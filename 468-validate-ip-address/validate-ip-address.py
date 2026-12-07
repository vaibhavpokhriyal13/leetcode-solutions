class Solution:
    def validIPAddress(self, queryIP: str) -> str:
        def IPv4(s):
            return s.isdigit() and 0<=int(s)<=255 and str(int(s))==s
            
        def IPv6(s):
            return all( c in '1234567890ABCDEFabcdef' for c in s) and 1<=len(s)<=4

        if queryIP.count(".")==3 and all(IPv4(i) for i in queryIP.split(".")):
            return "IPv4"
        if queryIP.count(":")==7 and all(IPv6(i) for i in queryIP.split(":")):
            return "IPv6"
        return "Neither"
        
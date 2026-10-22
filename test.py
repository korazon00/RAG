class Solution:
    def romanToInt(self, s: str) -> int:
        rom: dict = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }
        len_s = len(s)
        res = 0
        i = 0
        while i+1 < len_s:
            if rom[s[i]] >= rom[s[i+1]]:
                res += rom[s[i]]
                i += 1
            else :
                res += (rom[s[i+1]] - rom[s[i]])
                i += 2
        if i+1 == len_s:
            res += rom[s[i]]
        return res

rooom = Solution()
print(rooom.romanToInt("VIX"))

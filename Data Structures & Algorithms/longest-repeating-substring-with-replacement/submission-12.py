class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        array = dict()
        l = 0
        maxf = 0
        for r in range(len(s)):
            array[s[r]] = 1 + array.get(s[r],0)
            maxf = max(maxf, array[s[r]])
            while (r - l + 1) - maxf > k:
                array[s[l]] = array.get(s[l],0) - 1
                l += 1
            else:
                longest = max(longest, r - l + 1)
            

        return longest
            
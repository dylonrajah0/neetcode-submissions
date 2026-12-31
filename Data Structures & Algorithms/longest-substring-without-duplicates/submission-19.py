class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0
        maxCount = 0
        seen = set()

        for i in range(0,len(s)):

            if s[i] in seen:

                while s[i] in seen:
                    seen.remove(s[left])
                    left += 1

            seen.add(s[i])
            maxCount = max(len(seen), maxCount)

        return maxCount

        
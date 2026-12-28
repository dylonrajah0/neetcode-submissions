class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        seen = {}
        left = 0
        right = 0
        longest = 0

        while right < len(s):

            char = s[right]

            if char not in seen:
                seen[char] = 1
            else:
                seen[char] += 1


            #check if we need to shrink
            if (right - left + 1) - max(seen.values()) > k:
                while (right - left +1) - max(seen.values()) > k:
                    seen[s[left]] -= 1 #guaranteed to be in
                    left += 1

            longest = max(longest, right-left+1)
            right += 1

        return longest

        
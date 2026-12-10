class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s): return ""

        s_freq = [0] * 52
        t_freq = [0] * 52
        dictionary = {}

        for index in range(26):
            dictionary[chr(ord('a') + index)] = index
            dictionary[chr(ord('A') + index)] = 26 + index

        for index in range(len(t)):
            s_freq[dictionary[s[index]]] += 1
            t_freq[dictionary[t[index]]] += 1

        matches = 0
        for index in range(52):
            if s_freq[index] >= t_freq[index]:
                matches += 1

        left = 0
        right = len(t)
        matching_substring = ''
        length_substring = len(s) + 1

        while left < right:
            if matches == 52:
                if (right - left) < length_substring:
                    length_substring = right - left
                    matching_substring = s[left:right]
                    if right - left == len(t): break
                else:
                    index = dictionary[s[left]]
                    s_freq[index] -= 1
                    if s_freq[index] == t_freq[index] - 1:
                        matches -= 1
                    left += 1

            elif right < len(s):
                index = dictionary[s[right]]
                s_freq[index] += 1
                if s_freq[index] == t_freq[index]:
                    matches += 1
                right += 1

            else: break

        return matching_substring

# Time complexity: O(s + t)
# Space complexity: O(s)

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s) or not t:
            return ""

        s_freq = [0] * 128
        t_freq = [0] * 128

        for ch in t:
            t_freq[ord(ch)] += 1

        matches = sum(1 for i in range(128) if t_freq[i] == 0)

        left = 0
        best_left = 0
        best_len = len(s) + 1

        for right, ch in enumerate(s):
            idx = ord(ch)
            s_freq[idx] += 1
            if s_freq[idx] == t_freq[idx]:
                matches += 1

            while matches == 128:
                window_len = right - left + 1
                if window_len < best_len:
                    best_len = window_len
                    best_left = left
                    if best_len == len(t):
                        return s[best_left:best_left + best_len]

                left_idx = ord(s[left])
                s_freq[left_idx] -= 1
                if s_freq[left_idx] == t_freq[left_idx] - 1:
                    matches -= 1
                left += 1

        return "" if best_len > len(s) else s[best_left:best_left + best_len]
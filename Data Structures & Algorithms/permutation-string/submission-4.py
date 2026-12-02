# Time complexity: O(n)
# Space complexity: O(1)

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s2) < len(s1): return False
        
        freqS1 = 26 * [0]
        freqS2 = 26 * [0]
        for index in range(len(s1)):
            freqS1[ord(s1[index]) - ord('a')] += 1
            freqS2[ord(s2[index]) - ord('a')] += 1

        matches = 0
        for index in range(26):
            if freqS1[index] == freqS2[index]:
                matches += 1

        for right in range(len(s1), len(s2)):
            if matches == 26:
                return True

            left = right - len(s1)
            leftIndex = ord(s2[left]) - ord('a')
            rightIndex = ord(s2[right]) - ord('a')

            freqS2[leftIndex] -= 1
            diffLeft = freqS2[leftIndex] - freqS1[leftIndex]
            if diffLeft == 0:
                matches += 1
            elif diffLeft == -1:
                matches -= 1
            
            freqS2[rightIndex] += 1
            diffRight = freqS2[rightIndex] - freqS1[rightIndex]
            if diffRight == 0:
                matches += 1
            elif diffRight == 1:
                matches -= 1

        return matches == 26
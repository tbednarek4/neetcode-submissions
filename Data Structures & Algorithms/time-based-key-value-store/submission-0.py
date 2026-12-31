from collections import defaultdict

class TimeMap:
    def __init__(self):
        self.data = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.data[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        temp = self.data.get(key)
        if not temp:
            return ''

        left, right = 0, len(temp) - 1
        if temp[right][0] <= timestamp:
            return temp[right][1]
        if temp[left][0] > timestamp:
            return ''

        while left < right:
            mid = (left + right + 1) // 2  # Round up to prevent infinite loop
            if temp[mid][0] <= timestamp:
                left = mid
            else:
                right = mid - 1

        return temp[left][1]
class TimeMap:
    # Use a dictionary to store the keys as keys, and value and timestamp
    # in a list as the values

    def __init__(self):
        self.keyStore = {} # key: [(val, timestamp)]

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.keyStore:
            self.keyStore[key] = []
        self.keyStore[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        values, res = self.keyStore.get(key, []), ""
        l, r = 0, len(values) - 1

        while l <= r:
            m = (l + r) // 2

            if values[m][1] <= timestamp:
                res = values[m][0]
                l = m + 1
            else:
                r = m - 1
        
        return res

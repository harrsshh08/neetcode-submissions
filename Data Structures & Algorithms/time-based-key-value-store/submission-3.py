class TimeMap:

    def __init__(self):
        self.store = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []
        
        self.store[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        res = ""

        if key in self.store:
            el = self.store[key]
            st = 0
            end = len(el) - 1

            while st <= end:
                mid = (st + end)//2
                if timestamp < el[mid][1]:
                    end = mid - 1
                if timestamp >= el[mid][1]:
                    res = el[mid][0] 
                    st = mid + 1
        return res

# https://leetcode.com/problems/number-of-recent-calls/?envType=study-plan-v2&envId=leetcode-75

class RecentCounter:
    def __init__(self):
        self.recent = []
        self.last = None

    def ping(self, t: int) -> int:
        self.recent.append(t)
        print("received", t)
        print("queue", self.recent)
        threshold = [t-3000, t]
        print("threshold", threshold)
        for r in range(len(self.recent)):
            if self.recent[r] < threshold[0]:
                print("removing", self.recent[r])
                self.recent.pop(r)
            else:
                print("valid", self.recent)
                print("===")
                return len(self.recent)
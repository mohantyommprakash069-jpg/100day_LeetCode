import random

class RandomizedCollection(object):

    def __init__(self):
        self.nums = []
        self.idx = {}

    def insert(self, val):
        if val not in self.idx:
            self.idx[val] = set()

        self.idx[val].add(len(self.nums))
        self.nums.append(val)

        return len(self.idx[val]) == 1

    def remove(self, val):
        if val not in self.idx or not self.idx[val]:
            return False

        remove_idx = self.idx[val].pop()

        last_val = self.nums[-1]
        last_idx = len(self.nums) - 1

        self.nums[remove_idx] = last_val

        self.idx[last_val].add(remove_idx)
        self.idx[last_val].discard(last_idx)

        self.nums.pop()

        if not self.idx[val]:
            del self.idx[val]

        return True

    def getRandom(self):
        return random.choice(self.nums)
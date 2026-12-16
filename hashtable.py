class Hashtable:
    def __init__(self, capacity):
        self.pairs = capacity * [None]
    def __len__(self):
        return len(self.pairs)
    def __setitem__(self, key, value):
        index = hash(key) % len(self)
        self.pairs[index] = (key, value)
    def __getitem__(self, key):
        index = hash(key) % len(self)
        pair = self.pairs[index]
        if pair is None:
            raise KeyError(key)
        return pair[1]
    def __contains__(self, key):
        try:
            self[key]
        except KeyError:
            return False
        else:
            return True
    def get(self, key, default=None):
        try:
            return self[key]
        except KeyError:
            return default

    def __delitem__(self, key):
        index = hash(key) % len(self)
        if self.pairs[index] is None:
            raise KeyError(key)
        else:
            self.pairs[index] = None

    def items(self):
        return [pair for pair in self.pairs if pair is not None]
class Reader:

    def __init__(self, filepath):
        self.filepath = filepath

    def readlines(self):
        with open(self.filepath) as f:
            lines = f.readlines()
            return lines



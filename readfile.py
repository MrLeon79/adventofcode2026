from os.path import dirname


class Readfile:
    def __init__(self, day, test=False):
        self.day = day
        self.test = test
        if test:
            self.file = '/data/day' + self.day + '_test'
        else:
            self.file = '/data/day' + self.day
        self.filepath = dirname(__file__) + self.file

    def readfile(self, separator='\n'):
        with open(file=self.filepath, mode='r', encoding="utf-8") as f:
            return f.read().split(separator)

    def readline_in_file(self):
        with open(file=self.filepath, mode='r', encoding="utf-8") as f:
            return f.readline()

class Policy:
    def __init__(self, holder, age, coverage):
        self._holder = holder
        self._age = age
        self._coverage = coverage

    def __str__(self):
        return f"Policy({self._holder}, жасы: {self._age}, сомасы: {self._coverage})"

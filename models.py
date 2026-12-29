"""Policy модулі"""
class Policy:
    def __init__(self, holder, age, coverage):
        if not holder or not str(holder).strip():
            raise ValueError("holder бос болмауы тиіс")
        self._holder = holder
        self._age = age
        self._coverage = coverage

    def premium(self, base_rate=2):
        factor = 1.5 if self._age < 25 or self._age > 60 else 1.0
        return self._coverage * (base_rate / 100) * factor

    def __str__(self):
        return f"Policy({self._holder}, жасы: {self._age}, сомасы: {self._coverage})"

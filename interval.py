from typing import Self

class Interval:
    def __init__(self, lower: int, upper: int):
        self.lower: int = lower
        self.upper: int = upper

    def __contains__(self, item) -> bool:
        return self.lower <= item <= self.upper

    def __repr__(self) -> str:
        return "Interval({}, {})".format(self.lower, self.upper)

    def __lt__(self, other: Self) -> bool:
        return (self.lower, self.upper) < (other.lower, other.upper)

    def __eq__(self, other: Self) -> bool:
        return (self.lower, self.upper) == (other.lower, other.upper)

    def __len__(self) -> int:
        return self.upper - self.lower + 1

    def intersects(self, other: Self) -> bool:
        return other.lower <= self.upper and other.upper >= self.lower

    def merge(self, other: Self) -> Self:
        if not self.intersects(other):
            raise ValueError("Intervals do not intersect")
        return Interval(min(self.lower, other.lower), max(self.upper, other.upper))

    def absorb(self, other: Self) -> bool:
        if self.intersects(other):
            self.lower = min(self.lower, other.lower)
            self.upper = max(self.upper, other.upper)
            return True
        return False

    def copy(self) -> Self:
        return Interval(self.lower, self.upper)

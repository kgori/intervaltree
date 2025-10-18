from interval import Interval
from typing import Self
import random


class IntervalTree:
    def __init__(self):
        self.root = None

    class Node:
        def __init__(self, interval: Interval):
            self.interval: Interval = interval
            self.left: Self | None = None
            self.right: Self | None = None
            self.max_upper: int = interval.upper
            self.priority: float = random.random()

        def update_max(self):
            self.max_upper = self.interval.upper
            if self.left:
                self.max_upper = max(self.max_upper, self.left.max_upper)
            if self.right:
                self.max_upper = max(self.max_upper, self.right.max_upper)

    def _rotate_right(self, y: Node) -> Node:
        if y.left is None:
            return y
        x = y.left
        y.left = x.right
        x.right = y
        y.update_max()
        x.update_max()
        return x

    def _rotate_left(self, x: Node) -> Node:
        if x.right is None:
            return x
        y = x.right
        x.right = y.left
        y.left = x
        x.update_max()
        y.update_max()
        return y

    def add(self, interval: Interval):
        self.root = self._add(self.root, interval)

    def _add(self, node: Node | None, interval: Interval) -> Node:
        if node is None:
            return self.Node(interval)

        if interval < node.interval:
            node.left = self._add(node.left, interval)
            if node.left.priority > node.priority:
                node = self._rotate_right(node)
            
        else:
            node.right = self._add(node.right, interval)
            if node.right.priority > node.priority:
                node = self._rotate_left(node)

        node.update_max()
        return node
        
    def as_list(self) -> list[Interval]:
        return list(self.intervals(self.root))

    def intervals(self, node: Node | None):
        if node is not None:
            yield from self.intervals(node.left)
            yield node.interval
            yield from self.intervals(node.right)

    def minimal_cover(self) -> list[Interval]:
        gen = self.intervals(self.root)
        merged: list[Interval] = []
        try:
            current = next(gen)
            current = current.copy()
            for interval in gen:
                if current.intersects(interval):
                    current.absorb(interval)
                else:
                    merged.append(current)
                    current = interval.copy()
            merged.append(current)
        except StopIteration:
            pass
        return merged

    def query_point(self, point: int) -> list[Interval]:
        return self.query(Interval(point, point))

    def query(self, interval: Interval) -> list[Interval]:
        result: list[Interval] = []
        self._query(self.root, interval, result)
        return result

    def _query(self, node: Node | None, interval: Interval, result: list[Interval]):
        if node is None:
            return

        if node.interval.intersects(interval):
            result.append(node.interval)

        if node.left and node.left.max_upper >= interval.lower:
            self._query(node.left, interval, result)

        self._query(node.right, interval, result)

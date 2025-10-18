from interval_tree import Interval, IntervalTree


def main():
    tree = IntervalTree()
    with open("ivls.txt") as fl:
        for line in fl:
            lower, upper = map(int, line.split())
            tree.add(Interval(lower, upper))

    orig = tree.as_list()
    minimized = tree.minimal_cover()
    print(len(orig), "intervals reduced to", len(minimized))
    for ivl in minimized:
        print(ivl, len(ivl))


if __name__ == "__main__":
    main()

import operator

def find3mostcommon(id_count):
    common = []
    sorted_count = dict(sorted(id_count.items(), key=operator.itemgetter(1), reverse=True))
    for id in sorted_count:
        common.append(id)
        if len(common) == 3:
            break
    return common

def find3leastcommon(id_count):
    common = []
    sorted_count = dict(sorted(id_count.items(), key=operator.itemgetter(1)))
    for id in sorted_count:
        common.append(id)
        if len(common) == 3:
            break
    return common

def getidcounts():
    ids = []
    with open("./day1/input.txt") as file:
        for line in file:
            ids.append(line.strip())
    ids = set(ids) #type: ignore
    id_count = {}
    for id in ids:
        id_count[id] = 0
    with open("./day1/input.txt") as file:
        for line in file:
            num = line.strip()
            for id in id_count:
                if num == id:
                    id_count[id] += 1
    return id_count

def multiplyids(common):
    product = 1
    for id in common:
        product = product * int(id)
    return product

def day1part1():
    id_count = getidcounts()
    common = find3mostcommon(id_count)
    return multiplyids(common)

def day1part2():
    id_count = getidcounts()
    common = find3leastcommon(id_count)
    return multiplyids(common)


if __name__ == "__main__":
    print(f"Part 1: {day1part1()}")
    print(f"Part 2: {day1part2()}")
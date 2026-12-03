from itertools import combinations


def mask(points):
    return sum(1 << j for j in points)


def minimum_uncovered(n):
    sets = [mask(s) for s in combinations(range(n), 5)]
    first = sets[0]
    result = []
    for j in range(6):
        second = mask([*range(j), *range(5, 10 - j)])
        left = [x for x in sets if (x & first).bit_count() < 2
                and (x & second).bit_count() < 3]
        result.append(min(sum((x & third).bit_count() < 4 for x in left)
                          for third in sets))
    return result


assert minimum_uncovered(11)[0] == 0
assert minimum_uncovered(12) == [35, 71, 98, 130, 160, 160]
print("All six orbits of ordered center pairs checked on 12 points.")



def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:

    res = [['.'] * dim for _ in range(dim)]

    # return res

    for x, y in stars:
        res[x][y] = '*' 

    return ["".join(star) for star in res]
print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))

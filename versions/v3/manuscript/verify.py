"""Check the inequality and its equality cases on small labeled graphs."""

from itertools import combinations
from math import gcd


def inertia(matrix):
    """Return the positive and zero counts, by exact integer congruence."""
    matrix = [row[:] for row in matrix]
    positive = 0
    while matrix:
        size = len(matrix)
        diagonal = next((index for index in range(size) if matrix[index][index]), None)
        if diagonal is None:
            off_diagonal = next(
                ((row, col) for row, col in combinations(range(size), 2) if matrix[row][col]),
                None,
            )
            if off_diagonal is None:
                return positive, size
            diagonal, other = off_diagonal
            for col in range(size):
                matrix[diagonal][col] += matrix[other][col]
            for row in range(size):
                matrix[row][diagonal] += matrix[row][other]

        pivot = matrix[diagonal][diagonal]
        positive += pivot > 0
        sign = 1 if pivot > 0 else -1
        remaining = [index for index in range(size) if index != diagonal]
        matrix = [
            [abs(pivot) * matrix[row][col] - sign * matrix[row][diagonal] * matrix[diagonal][col]
             for col in remaining]
            for row in remaining
        ]
        divisor = gcd(*(item for row in matrix for item in row))
        if divisor > 1:
            matrix = [[item // divisor for item in row] for row in matrix]
    return positive, 0


def graphs(order):
    edges = list(combinations(range(order), 2))
    for mask in range(1 << len(edges)):
        adjacency = [[0] * order for _ in range(order)]
        neighbors = [0] * order
        for index, (left, right) in enumerate(edges):
            if mask >> index & 1:
                adjacency[left][right] = adjacency[right][left] = 1
                neighbors[left] |= 1 << right
                neighbors[right] |= 1 << left
        yield adjacency, neighbors, mask.bit_count()


def component_profiles(neighbors):
    remaining = (1 << len(neighbors)) - 1
    profiles = []
    while remaining:
        reached = frontier = remaining & -remaining
        while frontier:
            vertex = (frontier & -frontier).bit_length() - 1
            frontier ^= 1 << vertex
            frontier |= neighbors[vertex] & ~reached
            reached |= frontier
        remaining ^= reached
        degrees = sorted(bits.bit_count() for vertex, bits in enumerate(neighbors)
                         if reached >> vertex & 1)
        if len(degrees) > 1:
            profiles.append(degrees)
    return profiles


def main():
    print('vertices  labeled graphs  connected  failures  equality  connected equality  rank-free equality')
    for order in range(2, 7):
        count = connected = fail_count = equal_count = connected_equal = rank_free_equal = 0
        for adjacency, neighbors, edge_count in graphs(order):
            count += 1
            degrees = [bits.bit_count() for bits in neighbors]
            profiles = component_profiles(neighbors)
            is_connected = len(profiles) == 1 and len(profiles[0]) == order
            connected += is_connected
            rank = order - inertia(adjacency)[1]
            threshold = 2 * edge_count - rank
            shifted = [
                [degrees[row] - threshold if row == col else -adjacency[row][col]
                 for col in range(order)]
                for row in range(order)
            ]
            positive, zero = inertia(shifted)
            failure = positive >= 2
            if failure != (edge_count >= 2 and max(degrees) <= 1):
                raise ArithmeticError(f'Failure classification disagrees for {adjacency}')
            equality = not failure and positive + zero >= 2
            nontrivial = [profile for profile in profiles if len(profile) >= 3]
            expected = (edge_count <= 1 or nontrivial in ([[2, 2, 2]], [[1, 1, 2, 2]])
                        or nontrivial == [[1, 1, 2]] and len(profiles) > 1)
            if equality != expected:
                raise ArithmeticError(f'Equality classification fails for {adjacency}')
            fail_count += failure
            equal_count += equality
            connected_equal += is_connected and equality
            if is_connected:
                for vertex in range(order):
                    shifted[vertex][vertex] += order - rank
                positive, zero = inertia(shifted)
                expected = (order in (2, 3) or order == 4 and profiles == [[1, 1, 2, 2]])
                if positive >= 2 or (positive + zero >= 2) != expected:
                    raise ArithmeticError(f'Rank-free bound or equality disagrees for {adjacency}')
                rank_free_equal += expected
        print(f'{order:>8}  {count:>14}  {connected:>9}  {fail_count:>8}  '
              f'{equal_count:>8}  {connected_equal:>18}  {rank_free_equal:>18}')


if __name__ == '__main__':
    main()

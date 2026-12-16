import itertools
import random
import unittest

from main import solve


def brute(n, edges):
    for k in range(n + 1):
        for comb in itertools.combinations(range(n), k):
            s = set(comb)
            if all(u in s or v in s for u, v in edges):
                return k
    return n


class EntryTest(unittest.TestCase):
    def test_random(self):
        rng = random.Random(3)
        graphs = []
        expected = []
        for _ in range(40):
            n = rng.randint(1, 16)
            pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
            rng.shuffle(pairs)
            edges = pairs[:rng.randint(0, len(pairs))]
            lines = [f"{n} {len(edges)}"] + [f"{u} {v}" for u, v in edges]
            graphs.append("\n".join(lines))
            expected.append(str(brute(n, edges)))
        data = (str(len(graphs)) + "\n" + "\n".join(graphs) + "\n").encode()
        self.assertEqual(solve(data), "\n".join(expected) + "\n")

    def test_examples(self):
        data = b"3\n5 5\n0 1\n1 2\n2 3\n3 4\n4 0\n4 6\n0 1\n0 2\n0 3\n1 2\n1 3\n2 3\n4 3\n0 1\n1 2\n2 3\n"
        self.assertEqual(solve(data), "3\n3\n2\n")


if __name__ == "__main__":
    unittest.main()

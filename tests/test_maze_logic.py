import unittest

from maze_logic import find_shortest_path


class MazeLogicTests(unittest.TestCase):
    def test_finds_shortest_path(self):
        maze = [
            "#####",
            "#S..#",
            "#.#.#",
            "#..E#",
            "#####",
        ]

        path = find_shortest_path(maze)

        self.assertEqual(len(path) - 1, 4)

    def test_returns_none_when_route_is_blocked(self):
        maze = [
            "#####",
            "#S#E#",
            "#####",
        ]

        self.assertIsNone(find_shortest_path(maze))

    def test_rejects_maze_with_missing_exit(self):
        maze = [
            "###",
            "#S#",
            "###",
        ]

        with self.assertRaises(ValueError):
            find_shortest_path(maze)


if __name__ == "__main__":
    unittest.main()

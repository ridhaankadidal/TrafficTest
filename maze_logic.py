from collections import deque


DEFAULT_MAZE = [
    "########",
    "#S.....#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#.####.#",
    "#......#",
    "######E#",
]


def validate_maze(maze):
    """Check that a maze is rectangular and has one start and one exit."""
    if not maze:
        raise ValueError("The maze cannot be empty.")

    width = len(maze[0])
    if width == 0:
        raise ValueError("Maze rows cannot be empty.")

    if any(len(row) != width for row in maze):
        raise ValueError("Every maze row must have the same length.")

    allowed_characters = {"#", ".", "S", "E"}
    for row in maze:
        invalid = set(row) - allowed_characters
        if invalid:
            raise ValueError(
                "Maze characters can only be #, ., S, or E."
            )

    start_count = sum(row.count("S") for row in maze)
    exit_count = sum(row.count("E") for row in maze)
    if start_count != 1 or exit_count != 1:
        raise ValueError("The maze must contain exactly one S and one E.")


def find_shortest_path(maze):
    """Return the shortest list of positions from S to E, or None."""
    validate_maze(maze)

    start = None
    end = None
    for row_index, row in enumerate(maze):
        for column_index, cell in enumerate(row):
            if cell == "S":
                start = (row_index, column_index)
            elif cell == "E":
                end = (row_index, column_index)

    positions_to_check = deque([start])
    visited = {start}
    previous_position = {}

    while positions_to_check:
        current = positions_to_check.popleft()

        if current == end:
            path = []
            while current != start:
                path.append(current)
                current = previous_position[current]
            path.append(start)
            path.reverse()
            return path

        row, column = current
        possible_moves = [
            (row - 1, column),
            (row + 1, column),
            (row, column - 1),
            (row, column + 1),
        ]

        for next_row, next_column in possible_moves:
            in_maze = (
                0 <= next_row < len(maze)
                and 0 <= next_column < len(maze[next_row])
            )
            next_position = (next_row, next_column)

            if (
                in_maze
                and maze[next_row][next_column] != "#"
                and next_position not in visited
            ):
                visited.add(next_position)
                previous_position[next_position] = current
                positions_to_check.append(next_position)

    return None

import tkinter as tk

from maze_logic import DEFAULT_MAZE, find_shortest_path


CELL_SIZE = 32
COLORS = {
    "wall": "#34435b",
    "wall_shadow": "#1d2940",
    "open": "#72c8d4",
    "start": "#29b573",
    "exit": "#f06464",
    "route": "#ffd166",
    "route_outline": "#17213b",
    "frame": "#1c2638",
}


def display_maze(maze, path):
    """Print the maze and mark the shortest route with *."""
    route = set(path)

    for row in range(len(maze)):
        line = ""
        for column in range(len(maze[row])):
            position = (row, column)
            if position in route and maze[row][column] not in ("S", "E"):
                line += "*"
            else:
                line += maze[row][column]
        print(line)


def wall_runs(maze):
    """Return continuous horizontal wall shapes."""
    runs = []
    for row_index, row in enumerate(maze):
        column_index = 0
        while column_index < len(row):
            if row[column_index] != "#":
                column_index += 1
                continue

            start = column_index
            while (
                column_index < len(row)
                and row[column_index] == "#"
            ):
                column_index += 1
            runs.append((row_index, start, column_index))
    return runs


def draw_maze(canvas, maze, path):
    """Draw a continuous illustrated maze without a visible cell grid."""
    rows = len(maze)
    columns = len(maze[0])
    width = columns * CELL_SIZE
    height = rows * CELL_SIZE

    canvas.delete("all")
    canvas.config(
        width=width,
        height=height,
        background=COLORS["open"],
        highlightthickness=0,
    )

    for row, start, end in wall_runs(maze):
        left = start * CELL_SIZE
        top = row * CELL_SIZE
        right = end * CELL_SIZE
        bottom = (row + 1) * CELL_SIZE
        canvas.create_rectangle(
            left + 3,
            top + 3,
            right + 3,
            bottom + 3,
            fill=COLORS["wall_shadow"],
            width=0,
        )
        canvas.create_rectangle(
            left,
            top,
            right,
            bottom,
            fill=COLORS["wall"],
            width=0,
        )

    route_points = []
    for row, column in path:
        route_points.extend(
            [
                column * CELL_SIZE + CELL_SIZE / 2,
                row * CELL_SIZE + CELL_SIZE / 2,
            ]
        )

    canvas.create_line(
        route_points,
        fill=COLORS["route_outline"],
        width=13,
        smooth=True,
        splinesteps=36,
    )
    canvas.create_line(
        route_points,
        fill=COLORS["route"],
        width=7,
        smooth=True,
        splinesteps=36,
    )

    for marker, color in (("S", COLORS["start"]), ("E", COLORS["exit"])):
        row, column = next(
            (row, column)
            for row, maze_row in enumerate(maze)
            for column, cell in enumerate(maze_row)
            if cell == marker
        )
        center_x = column * CELL_SIZE + CELL_SIZE / 2
        center_y = row * CELL_SIZE + CELL_SIZE / 2
        radius = CELL_SIZE * 0.38
        canvas.create_oval(
            center_x - radius,
            center_y - radius,
            center_x + radius,
            center_y + radius,
            fill=color,
            outline="white",
            width=3,
        )
        canvas.create_text(
            center_x,
            center_y,
            text=marker,
            fill="white",
            font=("Arial", 12, "bold"),
        )


def show_maze(maze, path):
    """Open a graphical maze viewer with the solved route."""
    root = tk.Tk()
    root.title("Maze Lab")
    root.configure(background=COLORS["frame"])

    title = tk.Label(
        root,
        text="Shortest route",
        background=COLORS["frame"],
        foreground="white",
        font=("Arial", 18, "bold"),
        padx=16,
        pady=12,
    )
    title.pack()

    canvas = tk.Canvas(root, background=COLORS["frame"], highlightthickness=0)
    canvas.pack(padx=16, pady=(0, 12))
    draw_maze(canvas, maze, path)

    moves = tk.Label(
        root,
        text=f"Moves needed: {len(path) - 1}",
        background=COLORS["frame"],
        foreground="#d7e4eb",
        font=("Arial", 12),
        padx=16,
        pady=12,
    )
    moves.pack()

    root.mainloop()


if __name__ == "__main__":
    shortest_path = find_shortest_path(DEFAULT_MAZE)

    if shortest_path is None:
        print("There is no route from S to E.")
    else:
        show_maze(DEFAULT_MAZE, shortest_path)

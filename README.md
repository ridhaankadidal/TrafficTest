# Maze Lab

A full-stack student project that finds the shortest route through a maze.
The FastAPI backend uses Python breadth-first search, while the browser
frontend lets users edit the maze and watch a car follow the returned route.

## Project files

- `app.py` starts the FastAPI web server.
- `maze_logic.py` contains the editable maze solver and default maze.
- `templates/index.html` contains the webpage structure.
- `static/styles.css` contains the interactive graphics and responsive design.
- `static/app.js` sends maze edits to the API and animates the car.
- `tests/test_maze_logic.py` checks the Python solver.

## Install and run

From the project folder:

```bash
python3 -m pip install -r requirements.txt
python3 app.py
```

Open `http://127.0.0.1:8000` in a browser.

For development auto-reload:

```bash
uvicorn app:app --reload
```

## API

- `GET /api/maze` returns the default maze.
- `POST /api/solve` receives `{ "maze": ["...", "..."] }`.
- The response contains the shortest path and move count.

The browser sends the edited maze to `/api/solve`. The Python solver in
`maze_logic.py` calculates the route, and the browser only animates it.

## Run tests

```bash
python3 -m unittest discover -s tests
```

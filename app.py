from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from maze_logic import DEFAULT_MAZE, find_shortest_path


PROJECT_DIRECTORY = Path(__file__).parent
STATIC_DIRECTORY = PROJECT_DIRECTORY / "static"
INDEX_FILE = PROJECT_DIRECTORY / "templates" / "index.html"


class MazeRequest(BaseModel):
    maze: list[str]


app = FastAPI(
    title="Maze Lab",
    description="An interactive shortest-route maze solver.",
)
app.mount("/static", StaticFiles(directory=STATIC_DIRECTORY), name="static")


@app.get("/")
def home():
    """Serve the interactive maze application."""
    return FileResponse(INDEX_FILE)


@app.get("/api/maze")
def get_default_maze():
    """Return the maze shown when the page loads."""
    return {"maze": DEFAULT_MAZE}


@app.post("/api/solve")
def solve_maze(request: MazeRequest):
    """Find the shortest route through the submitted maze."""
    try:
        path = find_shortest_path(request.maze)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

    if path is None:
        return {"path": None, "moves": None}

    return {
        "path": [list(position) for position in path],
        "moves": len(path) - 1,
    }


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)

const mazeElement = document.getElementById("maze");
const statusElement = document.getElementById("status");
const resultElement = document.getElementById("result");
const speedElement = document.getElementById("speed");
const speedValueElement = document.getElementById("speed-value");

let maze = [];
let selectedTool = "wall";
let animationTimer = null;

function setStatus(text, className = "") {
    statusElement.textContent = text;
    statusElement.className = `status-pill ${className}`.trim();
}

function setResult(title, text, icon = "?") {
    resultElement.innerHTML = `
        <span class="result-icon">${icon}</span>
        <div>
            <strong>${title}</strong>
            <p>${text}</p>
        </div>
    `;
}

function stopAnimation() {
    if (animationTimer !== null) {
        clearTimeout(animationTimer);
        animationTimer = null;
    }
}

function drawMaze(path = [], carPosition = null) {
    mazeElement.innerHTML = "";
    const route = new Set(path.map(position => position.join(",")));

    maze.forEach((row, rowIndex) => {
        row.forEach((cell, columnIndex) => {
            const button = document.createElement("button");
            const position = `${rowIndex},${columnIndex}`;
            button.type = "button";
            button.className = "cell";
            button.setAttribute(
                "aria-label",
                `Row ${rowIndex + 1}, column ${columnIndex + 1}`
            );

            if (carPosition && position === carPosition.join(",")) {
                button.classList.add("car");
                button.textContent = "🚗";
            } else if (route.has(position) && cell !== "S" && cell !== "E") {
                button.classList.add("route");
            } else if (cell === "#") {
                button.classList.add("wall");
            } else if (cell === "S") {
                button.classList.add("start");
                button.textContent = "S";
            } else if (cell === "E") {
                button.classList.add("exit");
                button.textContent = "E";
            }

            button.addEventListener("click", () => editCell(rowIndex, columnIndex));
            mazeElement.appendChild(button);
        });
    });
}

function editCell(row, column) {
    stopAnimation();
    const current = maze[row][column];

    if (selectedTool === "wall") {
        if (current === "S" || current === "E") {
            return;
        }
        maze[row][column] = current === "#" ? "." : "#";
    } else {
        moveMarker(row, column, selectedTool === "start" ? "S" : "E");
    }

    setStatus("Ready");
    setResult(
        "Maze changed",
        "Click \"Find shortest route\" to solve the new maze.",
        "✎"
    );
    drawMaze();
}

function moveMarker(row, column, marker) {
    if (maze[row][column] === "#") {
        maze[row][column] = ".";
    }

    maze.forEach((mazeRow, rowIndex) => {
        mazeRow.forEach((cell, columnIndex) => {
            if (cell === marker) {
                maze[rowIndex][columnIndex] = ".";
            }
        });
    });

    maze[row][column] = marker;
}

function animateRoute(path) {
    stopAnimation();
    let step = 0;
    const delay = Number(speedElement.value);

    setStatus("Car moving", "running");
    setResult(
        "Following the shortest route",
        "The car moves one square at a time.",
        "→"
    );
    drawMaze(path, path[0]);

    function moveNextStep() {
        step += 1;
        drawMaze(path, path[step]);

        if (step === path.length - 1) {
            animationTimer = null;
            setStatus("Route found", "success");
            setResult(
                `${path.length - 1} moves`,
                "The car reached E using the shortest route.",
                "✓"
            );
            return;
        }

        animationTimer = setTimeout(moveNextStep, delay);
    }

    animationTimer = setTimeout(moveNextStep, delay);
}

async function solveMaze() {
    stopAnimation();
    setStatus("Solving", "running");
    setResult("Asking Python", "The FastAPI server is finding the route.", "...");

    try {
        const response = await fetch("/api/solve", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ maze: maze.map(row => row.join("")) }),
        });
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "The server could not solve the maze.");
        }

        if (data.path === null) {
            setStatus("No route", "error");
            setResult(
                "No route from S to E",
                "Add an open path between the start and exit.",
                "!"
            );
            drawMaze();
            return;
        }

        animateRoute(data.path);
    } catch (error) {
        setStatus("Error", "error");
        setResult("Could not solve maze", error.message, "!");
        drawMaze();
    }
}

async function loadMaze() {
    try {
        const response = await fetch("/api/maze");
        if (!response.ok) {
            throw new Error("Could not load the default maze.");
        }

        const data = await response.json();
        maze = data.maze.map(row => row.split(""));
        drawMaze();
    } catch (error) {
        setStatus("Error", "error");
        setResult("Could not load maze", error.message, "!");
    }
}

document.querySelectorAll(".tool-button").forEach(button => {
    button.addEventListener("click", () => {
        selectedTool = button.dataset.tool;
        document.querySelectorAll(".tool-button").forEach(tool => {
            tool.classList.remove("selected");
        });
        button.classList.add("selected");
    });
});

document.getElementById("solve").addEventListener("click", solveMaze);

document.getElementById("reset").addEventListener("click", () => {
    stopAnimation();
    loadMaze();
    setStatus("Ready");
    setResult(
        "Maze reset",
        "The original maze has been restored.",
        "↻"
    );
});

speedElement.addEventListener("input", () => {
    const value = Number(speedElement.value);
    if (value <= 140) {
        speedValueElement.textContent = "Fast";
    } else if (value >= 380) {
        speedValueElement.textContent = "Slow";
    } else {
        speedValueElement.textContent = "Normal";
    }
});

loadMaze();

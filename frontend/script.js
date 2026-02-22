const API = "http://192.168.1.5:5000";

const boardDiv = document.getElementById("board");
const statusText = document.getElementById("status");

// create grid
for (let i = 0; i < 9; i++) {
    const cell = document.createElement("div");
    cell.className = "cell";
    cell.onclick = () => makeMove(i);
    boardDiv.appendChild(cell);
}

async function fetchState() {
    const res = await fetch(API + "/state");
    const data = await res.json();

    const cells = document.getElementsByClassName("cell");
    for (let i = 0; i < 9; i++) {
        cells[i].innerText = data.board[i];
    }

    if (data.winner !== "") {
        statusText.innerText = "Winner: " + data.winner;
    } else {
        statusText.innerText = "Turn: " + data.turn;
    }
}

async function makeMove(pos) {
    await fetch(API + "/move/" + pos, { method: "POST" });
    fetchState();
}

async function resetGame() {
    await fetch(API + "/reset", { method: "POST" });
    fetchState();
}

// Poll every 1 second
setInterval(fetchState, 1000);
fetchState();
from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)

# allow browser access from any origin
CORS(app, resources={r"/*": {"origins": "*"}}, supports_credentials=True)

# Shared Game State
game = {
    "board": ["", "", "", "", "", "", "", "", ""],
    "turn": "X",
    "winner": ""
}

# Winning combinations
wins = [
    [0,1,2],[3,4,5],[6,7,8],
    [0,3,6],[1,4,7],[2,5,8],
    [0,4,8],[2,4,6]
]

def check_winner():
    for combo in wins:
        a,b,c = combo
        if game["board"][a] != "" and game["board"][a] == game["board"][b] == game["board"][c]:
            game["winner"] = game["board"][a]
            return

@app.route("/state")
def state():
    return jsonify(game)

@app.route("/move/<int:pos>", methods=["POST"])
def move(pos):
    if game["winner"] != "":
        return jsonify(game)

    if game["board"][pos] == "":
        game["board"][pos] = game["turn"]
        check_winner()

        # Switch turn
        if game["winner"] == "":
            game["turn"] = "O" if game["turn"] == "X" else "X"

    return jsonify(game)

@app.route("/reset", methods=["POST"])
def reset():
    game["board"] = ["", "", "", "", "", "", "", "", ""]
    game["turn"] = "X"
    game["winner"] = ""
    return jsonify(game)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
from flask import Flask, render_template, jsonify, request

import sys
import os

# Allow Python to find the game files
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from game import Game


app = Flask(__name__)

game = Game()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/state")
def state():
    return jsonify({
        "game": game.get_state(),
        "controls": {
            "UP": game.control_system.get_action("UP"),
            "RIGHT": game.control_system.get_action("RIGHT"),
            "DOWN": game.control_system.get_action("DOWN"),
            "LEFT": game.control_system.get_action("LEFT")
        }
    })


@app.route("/press", methods=["POST"])
def press():
    data = request.json
    button = data.get("button")

    action = game.control_system.get_action(button)

    game.press_button(button)

    return jsonify({
        "success": True,
        "button": button,
        "action": action,
        "x": game.player.x,
        "y": game.player.y
    })

@app.route("/population", methods=["POST"])
def population():
    data = request.json
    value = data.get("population")

    try:
        value = int(value)
        game.update_population(value)

        return jsonify({
            "success": True
        })

    except (ValueError, TypeError):
        return jsonify({
            "success": False,
            "error": "Invalid population value"
        }), 400


if __name__ == "__main__":
    app.run(debug=True)
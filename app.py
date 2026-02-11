from flask import Flask, request
import itertools
import random
app = Flask(__name__)

data = {}

resolutions = {
	"rock": {
		"rock": "tie", # rock vs rock
		"paper": "loss", # rock vs paper
		"scissors": "win" # rock vs scissors
	},
	"paper": {
		"rock": "win", # paper vs rock
		"paper": "tie", # paper vs paper
		"scissors": "loss" # paper vs scissors
	},
	"scissors": {
		"rock": "loss", # scissors vs rock
		"paper": "win", # scissors vs paper
		"scissors": "tie" # scissors vs scissors
	}
}

# The opponent should see the opposite results of the player
opponent_resolutions = {
	"tie": "tie",
	"win": "loss",
	"loss": "win"
}

loadouts = list(itertools.combinations_with_replacement(["rock", "paper", "scissors"], 3))

def get_random_loadout():
    return list(random.choice(loadouts))

def resolve_battle(loadout):
    other = get_random_loadout()
    my_match_results = []
    for x in range(3):
        my_match_results.append(resolve(loadout[x], other[x]))
        opponent_results = []
        for result in my_match_results:
            opponent_results.append(opponent_resolutions[result])
    response = {
        "my_loadout": loadout,
        "opponent_loadout": other,
        "my_match_results": my_match_results
    }
    return response

def resolve(player_card, remote_player_card):
    return resolutions[player_card][remote_player_card]

@app.route("/")
def hello_world():
    return {"name": "goober"}

@app.route('/battle', methods=['POST'])
def battle():
    loadout = request.json
    results = resolve_battle(loadout)
    return results

# @app.route("/<player_id>/loadouts/<loadout_id>")
# def battle(player_id, loadout_id):
#     return {"name": "goober"}

if __name__ == '__main__':
    app.run(debug=True)

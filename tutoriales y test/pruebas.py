import json
import time
from pathlib import Path

dataplayer = {"name": "s", "skin": "s", "weapons": ["Little pencil"], "potions": [], "rublons": 0}
def save_data(namedatafile, savedata):
    with open(namedatafile, "w") as file:
        json.dump(savedata, file)
    return

def savegame(dataplayer):
    print("\x1b[10A\r\x1b[J", end="")
    time.sleep(1)
    DP_file = input("enter a name for this game please:\n")
    DP_file = Path("./saved_games_f/" + DP_file)
    if str(DP_file)[-5:] != ".json":
        DP_file = Path(str(DP_file) + ".json")

    save_data(namedatafile=DP_file,savedata=dataplayer)
    return
savegame(dataplayer=dataplayer)
import glob
import json

for p in sorted(glob.glob("grades/*.json")):
    g = json.load(open(p))
    for x in g["grades"] or []:
        if not x["pass"]:
            print(g["id"], "point", x["point"], "-", x["reason"])
"""Can the model be drawn with no crossings, base objects on top? And in which left-to-right order?

  python3 planarity.py model.json company,person,contact,dimension

Prints yes or no, and for each card the order of its links going around it. Left to right along the
top row follows the order printed for TOP. When the answer is no, at least one jumper is unavoidable.
Needs networkx (pip install networkx --break-system-packages)."""
import json, sys
import networkx as nx
m = json.load(open(sys.argv[1]))
base = sys.argv[2].split(",") if len(sys.argv) > 2 else [n["id"] for n in m["nodes"] if n["area"] == "base"]
g = nx.Graph()
g.add_edges_from((e["parent"], e["child"]) for e in m["edges"])
for b in base:
    g.add_edge("TOP", b)
ok, emb = nx.check_planarity(g)
print("no crossings possible with the base objects on top:", "yes" if ok else "no")
if ok:
    for n in ["TOP"] + [x for x in g if x != "TOP"]:
        print(n, "->", list(reversed(list(emb.neighbors_cw_order(n)))))

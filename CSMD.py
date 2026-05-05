import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

# Load the data
df = pd.read_excel('/content/Christus_Clinical_CSDM_Mapping_Merged (1).xlsx')

# FIX: Clean column names by stripping trailing/leading whitespace to avoid KeyErrors
df.columns = [c.strip() for c in df.columns]

df = df.dropna().astype(str)

cols = df.columns.tolist()

G = nx.DiGraph()
pos = {}
x_gap = 4
y_gap = 1.5

for i, col in enumerate(cols):
    values = df[col].unique()
    for j, val in enumerate(values):
        node = f"{col}:{val}"
        G.add_node(node, label=val, col=col)
        pos[node] = (i*x_gap, -j*y_gap)

edge_labels = {}
edge_styles = {}

for _, row in df.iterrows():
    bc = f"Business Capability:{row['Business Capability']}"
    ba = f"Business Application:{row['Business Application']}"
    aps = f"Application Service:{row['Application Service']}"
    bs = f"Business Service:{row['Business Service']}"
    bso = f"Business Service Offering:{row['Business Service Offering']}"

    if bc in G.nodes and ba in G.nodes:
        G.add_edge(bc, ba)
        edge_labels[(bc, ba)] = "Provided by"
        edge_styles[(bc, ba)] = "solid"


    if ba in G.nodes and aps in G.nodes:
        G.add_edge(ba, aps)
        edge_labels[(ba, aps)] = "Consumes"
        edge_styles[(ba, aps)] = "solid"

    if bs in G.nodes and aps in G.nodes:
        G.add_edge(bs, aps)
        edge_labels[(bs, aps)] = "Depends On"
        edge_styles[(bs, aps)] = "solid"

    if bso in G.nodes and bs in G.nodes:
        G.add_edge(bso, bs)
        edge_labels[(bso, bs)] = "Uses Reference Attribute"
        edge_styles[(bso, bs)] = "dashed"

labels = {n: G.nodes[n]['label'] for n in G.nodes()}

def get_color(node):
    col = G.nodes[node]['col']
    if col == "Business Capability":
        return "#3498DB"
    elif col == "Business Application":
        return "#1ABC9C"
    elif col == "Application Service":
        return "#F39C12"
    elif col == "Business Service":
        return "#2ECC71"
    elif col == "Business Service Offering":
        return "#9B59B6"
    else:
        return "#95A5A6"

node_colors = [get_color(n) for n in G.nodes()]

plt.figure(figsize=(22,14))

solid_edges = [e for e in G.edges() if edge_styles.get(e, "solid") == "solid"]
dashed_edges = [e for e in G.edges() if edge_styles.get(e, "solid") == "dashed"]

nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=2800)
nx.draw_networkx_labels(G, pos, labels=labels, font_size=7)

nx.draw_networkx_edges(G, pos, edgelist=solid_edges, edge_color="gray")
nx.draw_networkx_edges(G, pos, edgelist=dashed_edges, edge_color="gray", style="dashed")

nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7)

for i, col in enumerate(cols):
    plt.text(i*x_gap, 2, col, fontsize=12, weight='bold')


plt.axis('off')
plt.show()
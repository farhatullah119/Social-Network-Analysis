# Name       : Farhat Ullah
# Roll No    : 48
# Department : Data Science, 5th Semester
# University : University of Malakand
# Task No    : 48 - Social Network Analysis
# Instructor : Eng. Saddam Hussain 
# Libraries  : pip install networkx matplotlib

import matplotlib
matplotlib.use("Agg")  # save the chart to a file without opening a window
import matplotlib.pyplot as plt
import networkx as nx

# Friendships given in the task (each pair is one undirected edge)
TASK_EDGES = [("Ali", "Sara"), ("Ali", "Omar"), ("Sara", "Omar"),
              ("Omar", "Hina"), ("Hina", "Bilal")]


def analyse(edges):
    """Build the graph, then print degrees, centrality and the top person(s)."""
    # Step 1: build the undirected graph
    graph = nx.Graph()
    graph.add_edges_from(edges)

    # Step 2: degree = number of friends
    degrees = dict(graph.degree())
    # Degree centrality = degree / (number of people - 1)
    centrality = {person: round(value, 2)
                  for person, value in nx.degree_centrality(graph).items()}

    # Step 3: most connected person (all of them if there is a tie)
    highest = max(degrees.values())
    top = [person for person, degree in degrees.items() if degree == highest]

    print("Degrees:", degrees)
    print("Centrality:", centrality)
    print("Most connected:", ", ".join(top))
    return graph, top


def draw(graph, top, filename):
    """Save a picture of the network; the most connected person is orange."""
    colours = ["#f4a340" if person in top else "#7fb3d5" for person in graph]
    plt.figure(figsize=(7, 5))
    nx.draw_networkx(graph, nx.spring_layout(graph, seed=4), node_color=colours,
                     node_size=1800, font_size=11, edge_color="#8899a6", width=2)
    plt.title("Friendship network")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(filename, dpi=160)
    plt.close()


if __name__ == "__main__":
    print("--- Given data ---")
    network, leaders = analyse(TASK_EDGES)
    draw(network, leaders, "network.png")

    # Own test 1: Bilal gets three new friends and ties with Omar for first place
    print("\n--- Own test 1: new friendships for Bilal ---")
    analyse(TASK_EDGES + [("Bilal", "Ali"), ("Bilal", "Sara"), ("Bilal", "Omar")])

    # Own test 2: a different network where two people tie for first place
    print("\n--- Own test 2: a chain of four people ---")
    analyse([("Aman", "Zara"), ("Zara", "Kamran"), ("Kamran", "Noor")])

<div align="center">

# Social Network Analysis

**Finding the most connected person in a friendship network with Python and NetworkX.**

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-graph%20mining-f4a340)
![Task](https://img.shields.io/badge/Task-48-1b2a4a)

### [Live Demo](https://farhatullah119.github.io/Social-Network-Analysis/) · [PDF Report](report.pdf) · [Source Code](social_network.py)

</div>

## Student information

| Detail | Information |
|---|---|
| Name | Farhat Ullah |
| Roll No | 48 |
| Department | Data Science |
| Semester | 5th |
| University | University of Malakand |
| Instructor | Eng. Saddam Hussain 
| Task No | 48 |

## Features

- Undirected graph built with NetworkX
- Degree, degree centrality and most connected person (ties included)
- Saved network chart
- Interactive web demo: add or remove friendships and see results update

## Network

![Friendship network](network.png)

## Run it

```bash
pip install -r requirements.txt
python social_network.py
```

## Output

```text
--- Given data ---
Degrees: {'Ali': 2, 'Sara': 2, 'Omar': 3, 'Hina': 2, 'Bilal': 1}
Centrality: {'Ali': 0.5, 'Sara': 0.5, 'Omar': 0.75, 'Hina': 0.5, 'Bilal': 0.25}
Most connected: Omar

--- Own test 1: new friendships for Bilal ---
Degrees: {'Ali': 3, 'Sara': 3, 'Omar': 4, 'Hina': 2, 'Bilal': 4}
Centrality: {'Ali': 0.75, 'Sara': 0.75, 'Omar': 1.0, 'Hina': 0.5, 'Bilal': 1.0}
Most connected: Omar, Bilal

--- Own test 2: a chain of four people ---
Degrees: {'Aman': 1, 'Zara': 2, 'Kamran': 2, 'Noor': 1}
Centrality: {'Aman': 0.33, 'Zara': 0.67, 'Kamran': 0.67, 'Noor': 0.33}
Most connected: Zara, Kamran
```

## Viva notes

- **Node and edge:** a person and a friendship.
- **Undirected:** friendship works both ways.
- **Degree:** number of edges at a node.
- **Degree centrality:** degree / (n - 1). Omar: 3 / 4 = 0.75.

## Author

**Farhat Ullah** ([@farhatullah119](https://github.com/farhatullah119))

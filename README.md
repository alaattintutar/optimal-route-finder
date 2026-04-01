# Route Finder 🗺️

A Python program that computes the cheapest possible route across a grid from left to right, navigating around hazardous sinkholes. It utilizes Depth-First Search (DFS) with backtracking and branch-and-bound pruning optimization.

## 📝 Features
- Finds the cheapest route while avoiding sinkholes (`0`) and walking through valid path cells (`1`).
- Dynamically calculates the movement cost depending on proximity to sinkholes (direct contact, diagonal contact, or safe).
- Handles file I/O, reading grid topologies and costs from an input file, and generating a visual path map with costs into an output file.
- Prunes suboptimal paths to efficiently find the optimal answer faster.

## 🚀 How to Run
The program takes exactly two command-line arguments: the input file path and the output file path.
```bash
python route_finder.py <input_file> <output_file>
```

*Example command:*
```bash
python route_finder.py i1.txt out1.txt
```

## ⚙️ Algorithms Used
- **Depth-First Search (DFS)** for comprehensive path exploration.
- **Backtracking** to safely undo grid movements.
- **Branch and Bound Pruning** to stop traversing paths that already exceed the `best_cost` found so far.

---
*Developed for BBM103 Programming Assignment 4 (PA4).*

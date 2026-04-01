<div align="center">
  
# 🗺️ Optimal Route Finder

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Algorithms](https://img.shields.io/badge/Algorithm-DFS%20%7C%20Backtracking-purple?style=for-the-badge)
![Optimization](https://img.shields.io/badge/Optimization-Branch%20%26%20Bound-teal?style=for-the-badge)

*An algorithmic script finding the cheapest safe passage across a rigid grid by bypassing hazardous sinkholes.*

</div>

## 📌 Overview
The **Optimal Route Finder** is a pathfinding utility that maps out grid structures dynamically. By computing positional penalties, evaluating neighborhood proximity to hazards (`0`), and exhausting paths methodically, it yields the optimal, lowest-cost trajectory from start to finish.

## ✨ Core Features
- 📍 **Grid Pathfinding:** Systematically charts through coordinates, scanning paths strictly along valid surfaces (`1`) while evaluating bounds.
- 🧮 **Cost Scaling:** Proximity logic inherently penalizes routes near sinkholes (checking diagonal and direct neighbors seamlessly). 
- ⏱️ **Search Optimization:** Integrates strict branch-and-bound logic—immediately culling unviable trajectories that exceed existing best costs natively.
- 📁 **File Automation:** Loads topological grids directly from text references and renders formatted cost-reports to designated outputs natively.

## ⚙️ Technical Architecture
- **Language Stack:** Python 3+
- **Algorithm Pattern:** Depth-First Search (DFS) combined with rigorous recursive call stacks and array manipulations.
- **Backtracking Mechanism:** Clean tracking of visited matrices (`temp_field`) and active route populations recursively managed per branch natively.

## 🚀 Getting Started
Launch the path processor through your terminal:

```bash
# Execute using provided test files
python route_finder.py <input_matrix.txt> <output_destination.txt>
```

*Example Execution:*
```bash
python route_finder.py i1.txt o1.txt
```

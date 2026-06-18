# A* Robot Delivery Simulator 🤖📦

A Python visualization project that demonstrates the A* (A-Star) pathfinding algorithm in a robot delivery scenario.

## Features

* A* Pathfinding Algorithm
* Multi-destination route planning
* Interactive obstacle removal
* Animated robot movement
* Statistics panel
* Path cost calculation
* Nodes expanded tracking
* Custom game-style assets
* Sound effect when collecting boxes

## Project Scenario

A delivery robot starts from a given position and must collect four colored boxes:

* Red Box
* Blue Box
* Yellow Box
* Green Box

After collecting all boxes, the robot reaches the final goal while always following the optimal path calculated using the A* algorithm.

The user can press **D** to remove a predefined obstacle and instantly recalculate a new optimal route.

---

## Technologies Used

* Python 3
* Pygame
* A* Search Algorithm

---

## Project Structure

```text
.
├── assets/
│   ├── red_box.png
│   ├── blue_box.png
│   ├── yellow_box.png
│   ├── green_box.png
│   ├── wall.png
│   ├── icons8-wall-e-48.png
│   └── pickup.wav
│
├── main.py
├── astar.py
├── renderer.py
├── robot.py
├── grid_data.py
├── assets_loader.py
└── README.md
```

## How to Run

Install Pygame:

```bash
pip install pygame
```

Run the project:

```bash
python main.py
```

---

## Controls

| Key | Action                               |
| --- | ------------------------------------ |
| D   | Delete obstacle and recalculate path |

---

## Statistics Displayed

* Total Path Cost
* Nodes Expanded
* Cost Before Obstacle Removal
* Cost After Obstacle Removal
* Cost Difference
* Segment Costs Between Destinations

---

## Author

Abdallah

Faculty of Computing and Data Science

---

## Preview

A robot navigates through a grid environment, collects colored boxes, avoids obstacles, and dynamically recalculates the optimal route when the environment changes.

## Preview

![Project Preview](preview.png)

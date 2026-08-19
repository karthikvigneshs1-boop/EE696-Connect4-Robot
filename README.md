# Connect Four Robot System

**Author:** Karthik Vignesh Senthilnathan  
**Student Number:** 25254604

Autonomous Connect Four robot system using ROS 2 (Humble), OpenManipulator-X,
YOLO-based computer vision, and Monte Carlo Tree Search (MCTS) AI.

## Packages
- **ros_c4** — Main game controller and launch files
- **ros_c4arm** — Robot arm driver (Dynamixel SDK direct control)
- **ros_c4cv** — YOLO board state detection and camera processing
- **ros_c4gameplay** — MCTS AI move engine
- **ros_c4msgs** — Custom ROS 2 messages and services
- **c4_gui_pkg** — PyQt5 GUI for game configuration and display

## How to Run

Build the workspace:
```bash
./rebuild.sh
```

Start the core system (camera, arm, vision, AI, game controller):
```bash
bash run.sh
```

Start the GUI (in a separate terminal):
```bash
bash run_gui.sh
```

## Game Configuration
- **Turn Order** — Human or Robot moves first
- **Counter Colour** — Human Red / Robot Yellow or vice versa
- **Difficulty** — Easy (25 rollouts), Hard (150 rollouts), Impossible (1500 rollouts)

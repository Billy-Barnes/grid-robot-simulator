# Grid Robot Simulator

## Overview: 
A Python-based grid robot simulator that allows users to choose between navigating a robot around a square grid, controlling it manually with WASD keys or use Breadth-First Search (BFS) to find the shortest valid path to the destination automatically.
The grid contains randomly generated obstacles (#) to avoid and a destination (D) to reach.

## Features:

### Grid and Environment

- Customisable square grid size.
- Randomly generated obstacles.
- Start position and destination displayed on the grid.
- Visual representation of the robot, obstacles and destination.

### Manual Navigation

- User-controlled movement using the WASD keys.
- Boundary and obstacle collision detection.
- Movement trail showing the robot's previous positions.
- Destination detection.

### Automatic Navigation

- Breadth-First Search (BFS) shortest-path algorithm.
- Automatic route finding around obstacles.
- Detection of situations where no valid route exists.
- Option to animate the robot following its calculated route or display the completed path.

### Validation and Testing

- User input validation.
- Movement testing using assertions.

## Technologies:

- ***Python:*** Core programming language
- ***Breadth-First Search:*** Algorithm used to find the shortest path.
- ***Python libraries:***
    - `random`: Generate random obstacles.
    - `queue`: Manages the BFS search queue.
    - `time`: Measures execution time.

## Screenshots

### Grid Setup

![Grid Setup](Images/Grid%20Plot.png)

### BFS Pathfinding

![BFS Pathfinding](Images/BFS%20Path.png)

## Demo Videos

- [Manual Navigation Demo](Videos/Simulator-Demo%201,%20Manual%20Naviation.mp4)
- [Automatic Navigation Demo](Videos/Simulator-Demo%202,%20Auto%20Navigation.mp4)


# City Route Finding System

A beginner-friendly Python project that represents a city as a **Graph** and helps users find routes between different locations. This project demonstrates important Data Structures and Algorithms (DSA) concepts such as **Graph, BFS, DFS, and Dijkstra's Shortest Path Algorithm**.

## 1. Project Overview

The City Route Finding System is a Python-based project that helps users explore different locations in a city and find the shortest routes between them.

The city contains 17 predefined locations connected through roads with specific distances in kilometres.

The project provides the following options:

1. Find Best Route
2. Explore City using DFS
3. Find Nearby Locations
4. Show All Locations
5. Exit

## 2. Features

### 1. Find Best Route
- Takes the current location and destination from the user.
- Finds the shortest-distance route using Dijkstra's algorithm.
- Displays the complete route.
- Calculates the total distance in kilometres.
- Displays estimated travel time for Walk, Bike, Rikshaw, Car, and Bus.

### 2. Explore City (DFS)
- Takes a starting location from the user.
- Explores connected locations using Depth-First Search (DFS).
- Displays every visited location.
- Calculates the distance from the starting location.
- Displays estimated walking and bike time.
- Shows the total number of locations explored.

### 3. Find Nearby Locations
- Asks the user to enter their current location.
- Allows the user to select a category.
- Finds all reachable locations belonging to that category.
- Sorts locations according to distance.
- Displays location name, distance, route, walking time, and bike time.

### 4. Show All Locations
Displays all available locations in the city.

## 3. Locations Included

The project contains 17 locations:

| Category | Locations |
|---|---|
| Schools | School 1, School 2, School 3 |
| Colleges | College 1, College 2, College 3 |
| Bus Stands | Bus Stand 1, Bus Stand 2 |
| Railway Station | Railway Station |
| Markets | Market 1, Market 2, Market 3 |
| Hospitals | Hospital 1, Hospital 2 |
| Other | Airport, City Park, Shopping Mall |

## 4. Algorithms Used

### Graph
The city is represented using a graph.

- Vertices represent different city locations.
- Edges represent roads connecting locations.
- Edge weights represent distances in kilometres.

The graph is implemented using an adjacency list in Python.

### BFS (Breadth-First Search)
BFS is used to traverse the graph level by level.

It uses a queue to visit connected locations.

### DFS (Depth-First Search)
DFS explores one path as deeply as possible before returning and exploring another path.

It is implemented using recursion.

### Dijkstra's Algorithm
Dijkstra's algorithm finds the shortest-distance path between two locations in a weighted graph.

It calculates the minimum total distance from the starting location to the destination.

### Sorting
Sorting is used in the nearby locations feature to arrange locations from the shortest distance to the longest distance.

## 5. Vehicle Speeds

The project uses the following assumed vehicle speeds:

| Transport | Speed |
|---|---|
| Walk | 5 km/h |
| Bike | 40 km/h |
| Rikshaw | 20 km/h |
| Car | 50 km/h |
| Bus | 30 km/h |

Travel time is calculated using:

**Time = Distance / Speed**

The calculated time is displayed in hours and minutes.

Note: These are assumed speeds for educational purposes. Actual travel time may vary.

## 6. Technologies Used

- Programming Language: Python
- Data Structure: Graph
- Algorithms: BFS, DFS, Dijkstra
- Data Storage: Python Lists and Dictionaries
- Interface: Command Line Interface (CLI)

## 7. Requirements

To run this project, you need:

- Python 3.x
- VS Code or any Python-supported editor
- Terminal or Command Prompt

No external Python libraries are required.

## 8. How to Run the Project

Follow these steps:

1. Install Python on your computer.
2. Open VS Code.
3. Create a Python file named `city_route_finding.py`.
4. Copy and paste the project code into the file.
5. Save the file.
6. Open the terminal.
7. Run the following command:

```bash
python city_route_finding.py
```

## 9. Main Functions Used

| Function | Purpose |
|---|---|
| `match_location()` | Matches the entered location name with available locations. |
| `select_location()` | Allows users to select a location by name or number. |
| `show_all_locations()` | Displays all available city locations. |
| `travel_time()` | Calculates estimated travel time. |
| `bfs()` | Performs Breadth-First Search. |
| `dijkstra()` | Finds the minimum-distance route. |
| `find_best_route()` | Finds and displays the shortest-distance route. |
| `dfs()` | Performs Depth-First Search recursively. |
| `explore_city()` | Starts the city exploration process using DFS. |
| `nearby_locations()` | Finds and sorts nearby locations by distance. |

## 10. Project Limitations

- Locations and road distances are predefined.
- The project does not use real-time GPS.
- Vehicle speeds are assumed.
- Traffic conditions are not considered.
- The project uses a small sample city graph.
- BFS finds a path with the minimum number of edges, not necessarily the minimum distance.

## 11. Future Improvements

In the future, this project can be improved by:

- Adding more city locations.
- Adding a graphical user interface (GUI).
- Integrating Google Maps or other map services.
- Adding real-time traffic information.
- Adding GPS-based current location detection.
- Calculating the fastest route for different vehicles.
- Allowing users to add new locations and roads.

## 12. Learning Outcomes

Through this project, we learned:

- How to represent real-world problems using graphs.
- How to implement BFS and DFS.
- How Dijkstra's algorithm finds the shortest-distance route.
- How to use Python lists and dictionaries.
- How to apply sorting algorithms and recursion.
- How Data Structures and Algorithms can solve real-world navigation problems.

## 13. Project Information

**Project Name:** City Route Finding System

**Programming Language:** Python

**Subject:** Data Structures and Algorithms (DSA)

**Main Concepts:** Graph, BFS, DFS, Dijkstra's Algorithm

**Project Type:** Educational / Academic Project

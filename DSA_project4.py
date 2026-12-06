speed = {
    "Walk": 5,
    "Bike": 40,
    "Rikshaw": 20,
    "Car": 50,
    "Bus": 30
}

# CITY LOCATIONS

locations = [
    "School 1", "School 2", "School 3",
    "College 1", "College 2", "College 3",
    "Bus Stand 1", "Bus Stand 2",
    "Railway Station",
    "Market 1", "Market 2", "Market 3",
    "Hospital 1", "Hospital 2",
    "Airport", "City Park", "Shopping Mall"
]

# CITY GRAPH

city = {
    "School 1": [("School 2", 2), ("College 1", 3)],
    "School 2": [("School 1", 2), ("School 3", 3), ("Market 1", 2)],
    "School 3": [("School 2", 3), ("Bus Stand 1", 4)],
    "College 1": [("School 1", 3), ("College 2", 2), ("Market 1", 4)],
    "College 2": [("College 1", 2), ("College 3", 3), ("Bus Stand 1", 3), ("Railway Station", 5)],
    "College 3": [("College 2", 3)],
    "Bus Stand 1": [("School 3", 4), ("College 2", 3), ("Bus Stand 2", 3)],
    "Bus Stand 2": [("Bus Stand 1", 3), ("Railway Station", 2), ("Market 2", 3)],
    "Railway Station": [("Bus Stand 2", 2), ("College 2", 5), ("Airport", 12)],
    "Market 1": [("School 2", 2), ("College 1", 4), ("Market 2", 3), ("Hospital 1", 2)],
    "Market 2": [("Market 1", 3), ("Bus Stand 2", 3), ("Market 3", 2), ("Shopping Mall", 2)],
    "Market 3": [("Market 2", 2)],
    "Hospital 1": [("Market 1", 2), ("Hospital 2", 3), ("City Park", 4)],
    "Hospital 2": [("Hospital 1", 3), ("Airport", 8)],
    "Airport": [("Hospital 2", 8), ("Railway Station", 12)],
    "City Park": [("Hospital 1", 4), ("Shopping Mall", 3)],
    "Shopping Mall": [("Market 2", 2), ("City Park", 3)]
}

# LOCATION MATCHING

def match_location(name):
    name = " ".join(name.strip().lower().replace("-", " ").split())
    for place in locations:
        check = " ".join(place.lower().replace("-", " ").split())
        if name == check:
            return place
    return None

# SELECT LOCATION

def select_location(message):
    print("\nAvailable Locations:")
    for i, place in enumerate(locations):
        print(i + 1, ".", place)

    while True:
        value = input("\n" + message).strip()

        if value.isdigit():
            number = int(value)
            if 1 <= number <= len(locations):
                return locations[number - 1]

        place = match_location(value)
        if place:
            return place

        print("Invalid input! Enter a valid name or number.")

# SHOW ALL LOCATIONS

def show_all_locations():
    print("\n========== ALL CITY LOCATIONS ==========")
    for i, place in enumerate(locations):
        print(i + 1, ".", place)

# TRAVEL TIME

def travel_time(km, vehicle):
    minutes = (km / speed[vehicle]) * 60
    hours = int(minutes // 60)
    mins = round(minutes % 60)

    if mins == 60:
        hours += 1
        mins = 0

    if hours > 0:
        return str(hours) + " hr " + str(mins) + " min"
    return str(mins) + " min"

# BFS

def bfs(start, end):
    queue = [start]
    visited = [start]
    previous = {start: None}

    while queue:
        current = queue.pop(0)

        if current == end:
            break

        for next_place, km in city[current]:
            if next_place not in visited:
                visited.append(next_place)
                previous[next_place] = current
                queue.append(next_place)

    if end not in visited:
        return None

    route = []
    current = end

    while current is not None:
        route.append(current)
        current = previous[current]

    return route[::-1]

# DIJKSTRA

def dijkstra(start, end):
    distance = {place: float("inf") for place in locations}
    previous = {place: None for place in locations}
    visited = []

    distance[start] = 0

    while len(visited) < len(locations):
        current = None
        smallest = float("inf")

        for place in locations:
            if place not in visited and distance[place] < smallest:
                smallest = distance[place]
                current = place

        if current is None:
            break

        if current == end:
            break

        visited.append(current)

        for next_place, km in city[current]:
            new_distance = distance[current] + km

            if new_distance < distance[next_place]:
                distance[next_place] = new_distance
                previous[next_place] = current

    if distance[end] == float("inf"):
        return None, None

    route = []
    current = end

    while current is not None:
        route.append(current)
        current = previous[current]

    return distance[end], route[::-1]

# FIND BEST ROUTE

def find_best_route():
    print("\n========== FIND BEST ROUTE ==========")

    start = select_location("Enter current location: ")
    end = select_location("Enter destination location: ")

    if start == end:
        print("\nYou are already at your destination!")
        return

    route = bfs(start, end)
    km, shortest_route = dijkstra(start, end)

    if km is None:
        print("\nNo route available!")
        return

    print("\n========== BEST ROUTE ==========")
    print("\nShortest Distance Route:")
    print(" --> ".join(shortest_route))
    print("\nTotal Distance:", km, "KM")

    print("\n========== TRAVEL TIME ==========")
    for vehicle in speed:
        print(vehicle, ":", travel_time(km, vehicle))

# DFS

def dfs(current, visited, distance):
    visited.append(current)

    print("\nLocation:", current)
    print("Distance from starting point:", distance, "KM")
    print("Walking Time:", travel_time(distance, "Walk"))
    print("Bike Time:", travel_time(distance, "Bike"))

    for next_place, km in city[current]:
        if next_place not in visited:
            dfs(next_place, visited, distance + km)

# EXPLORE CITY

def explore_city():
    print("\n========== EXPLORE CITY (DFS) ==========")
    start = select_location("Enter starting location: ")
    visited = []
    dfs(start, visited, 0)
    print("\nTotal Locations Explored:", len(visited))

# NEARBY LOCATIONS

def nearby_locations():
    print("\n========== FIND NEARBY LOCATIONS ==========")
    start = select_location("Enter current location: ")

    categories = {
        "1": "School",
        "2": "College",
        "3": "Bus Stand",
        "4": "Market",
        "5": "Hospital",
        "6": "Railway Station",
        "7": "Airport",
        "8": "City Park",
        "9": "Shopping Mall"
    }

    print("\nSelect Category:")
    for key, value in categories.items():
        print(key + ".", value)

    choice = input("\nEnter category number: ").strip()

    if choice not in categories:
        print("\nInvalid category!")
        return

    category = categories[choice]
    nearby = []

    for place in locations:
        if place != start and place.lower().startswith(category.lower()):
            km, route = dijkstra(start, place)
            if km is not None:
                nearby.append((place, km, route))

    if not nearby:
        print("\nNo nearby locations available!")
        return

    nearby.sort(key=lambda x: x[1])

    print("\n========== NEARBY LOCATIONS ==========")
    print("Current Location:", start)
    print("Selected Category:", category)

    for i, item in enumerate(nearby):
        place, km, route = item

        print("\n------------------------------")
        print("Rank:", i + 1)
        print("Location:", place)
        print("Distance:", km, "KM")
        print("Route:", " --> ".join(route))
        print("Walking Time:", travel_time(km, "Walk"))
        print("Bike Time:", travel_time(km, "Bike"))

    print("\nTotal Locations Found:", len(nearby))

# MAIN MENU

while True:
    print("\n\n======================================")
    print("       CITY ROUTE FINDING SYSTEM")
    print("======================================")
    print("1. Find Best Route (BFS)")
    print("2. Explore City (DFS)")
    print("3. Find Nearby Locations")
    print("4. Show All Locations")
    print("5. Exit")

    choice = input("\nEnter choice: ").strip()

    if choice == "1":
        find_best_route()
    elif choice == "2":
        explore_city()
    elif choice == "3":
        nearby_locations()
    elif choice == "4":
        show_all_locations()
    elif choice == "5":
        print("\nThank you for using City Route Finding System!")
        break
    else:
        print("\nInvalid choice! Enter 1 to 5.")

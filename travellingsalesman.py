import math

def distance(city1, city2):
  x1, y1 = city1
  x2, y2 = city2
  
  return math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)

def nearest_neighbor_tsp(cities):
  num_cities = len(cities)
  unvisited = set(range(num_cities))
  tour = [0]
  unvisited.remove(0)
  while unvisited:
    current_city = tour[-1]
    nearest_city = min(unvisited, key=lambda city: distance(cities[current_city],cities[city]))
    tour.append(nearest_city)
    unvisited.remove(nearest_city)
  tour.append(tour[0])
  
  return tour

cities = [(0, 0), (2, 4), (3, 1), (5, 3)]
tour = nearest_neighbor_tsp(cities)

total_distance = sum(distance(cities[tour[i]], cities[tour[i + 1]]) for i in range(len(tour) - 1))
print("Optimal tour order:", tour)
print("Total distance of the tour:", total_distance)

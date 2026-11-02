from collections import deque
import random


class PathFinder:
    def __init__(self):
        self.grid = []

    def get_random_path(self, ghost, target):
        if target.coordinates == ghost.current_position.coordinates:
            return []
        
        neighbors = self.__get_neighbors(ghost.current_position)
        next_position = random.choice(neighbors)
        return [next_position]

    def get_shortest_path(self, ghost, target, grid):
        self.grid = grid
        current = ghost.current_position
        visited = {current: None}
        queue = deque([current])

        if target.coordinates == current.coordinates:
            return []

        while queue:
            current = queue.popleft()

            neighbors = self.__get_neighbors(current)
            for neighbor in neighbors:
                if neighbor in visited:
                    continue

                visited[neighbor] = current
                if neighbor.coordinates == target.coordinates:
                    return self.__get_valid_path(visited, target)

                queue.append(neighbor)
        return []
                
    def __get_valid_path(self, visited, target):
        path = []
        current = target
        while current:
            path.append(current)
            current = visited[current]

        path.reverse()
        return path[1:]
    
    def __get_neighbors(self, current_cell):
        x, y = current_cell.coordinates

        neighbors = []
        if y + 1 < len(self.grid):
            cell = self.grid[y+1][x]
            if cell.walls['top']:
                neighbors.append(cell)

        if x + 1 < len(self.grid[y]):
            cell = self.grid[y][x+1]
            if cell.walls['left']:
                neighbors.append(cell)

        if x - 1 >= 0:
            cell = self.grid[y][x-1]
            if cell.walls['right']:
                neighbors.append(cell)

        if y - 1 >= 0:
            cell = self.grid[y-1][x]
            if cell.walls['bottom']:
                neighbors.append(cell)

        return neighbors

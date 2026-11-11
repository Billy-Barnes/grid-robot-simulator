#%% Testing

import grid_robot_simulator as sim

sim.grid_max = 10
sim.obstacle_list = [[2, 3], [4,6]]
sim.destination = [9, 9]

# movement testing
def test_movement():
    assert sim.movement_func([5, 5], 2, 1) == ([7, 6], True)
    assert sim.movement_func([7, 6], -3, 2) == ([4, 8], True)
    assert sim.movement_func([4, 8], 7, 0) == ([4, 8], False)
    assert sim.movement_func([4, 8], 0, -8) == ([4, 0], True)

    print("movement tests passed! \n")

    # Obstical and Movement Testing
    assert sim.movement_func([0, 0], 4, 6) == ([0, 0], False)
    assert sim.movement_func([7, 2], -5, 1) == ([7, 2], False)

    print("Obsticles tests passed! \n")

    # Boundary Testing
    assert sim.movement_func([8, 5], 1, 4) == ([9, 9], True)
    assert sim.movement_func([3, 6], -12, 3) == ([3, 6], False)
    assert sim.movement_func([7, 2], 1, 404) == ([7, 2], False)

    print("Boundaries tests passed! \n")

# BFS shortest path test
def test_BFS_shortest_path():
    sim.grid_max = 4
    sim.obstacle_list = []
    sim.destination = [4, 4]
    sim.position = [0, 0]

    path, success = sim.bfs()

    assert success == True
    assert path[0] == (0, 0)
    assert path[-1] == (4, 4)
    assert len(path) - 1 == 8
    print("BFS shortest path test passed! \n")

# BFS path validation tests

def test_BFS_path_validation():
    sim.grid_max = 4
    sim.position = [0, 0]
    sim.destination = [4, 4]
    sim.obstacle_list = []

    path, success = sim.bfs()

    assert success == True
    assert all(0 <= row <= sim.grid_max and 0 <= column <= sim.grid_max for (row, column) in path)
    assert all(coord not in sim.obstacle_list for coord in path)

    print("BFS path validation tests passed! \n")

# BFS obstacle avoidance test

def test_BFS_obstacle_avoidance():
    sim.grid_max = 4
    sim.position = [0, 0]
    sim.destination = [4, 4]
    sim.obstacle_list = [[1, 0], [2, 0], [2, 1], [2, 2]]

    path, success = sim.bfs()

    assert success == True
    assert all(tuple(obstacle) not in path for obstacle in sim.obstacle_list)
    print("BFS obstacle avoidance test passed! \n")


# BFS no possible route test

def test_BFS_no_possible_route():
    sim.grid_max = 2
    sim.position = [0, 0]
    sim.destination = [2, 2]
    sim.obstacle_list = [[1, 2], [2, 1]]

    path, success = sim.bfs()

    assert success == False
    assert path == []
    print("BFS no possible route test passed! \n")


# %%

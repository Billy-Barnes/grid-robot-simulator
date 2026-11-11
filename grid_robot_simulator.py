#%% Functions and Variables


import random 
import queue
import time


# grid Boundries
grid_max = ()

# movement vectors
U = [-1, 0]
D = [1, 0]
L = [0, -1]
R = [0, 1]
directions = [U, D, L, R]

# BFS Variables
neighbours = []
path = []
trail = []


# Obsticals and Destination
obstacle_list = []
position = [0, 0]

# Functions

# Plotting Function
def plot_grid(shown_position, short_path=None, trail=None):
    for column in range(grid_max + 1):
        for row in range(grid_max + 1):
            if row == shown_position[0] and column == shown_position[1]:
                print("R", end=" ")
            elif any(coord == [row, column] for coord in obstacle_list):
                print("#", end=" ")
            elif [row, column] == destination:
                print("D", end=" ")
            elif trail and (row, column) in trail:
                print("+", end=" ")
            elif short_path and (row, column) in short_path:
                print("+", end=" ")
            else:
                print("", end="  ")

            
        print()


# Movement Function
def movement_func(position, m, n):
    if isinstance(position, list) and len(position) == 2:                           
        if isinstance(position[0], int) and isinstance(position[1], int):           # Validate current robot position
            if isinstance(m, int) and isinstance(n, int):                           # Validate requested movement values
                if 0 <= position[0] + m <= grid_max and 0 <= position[1] + n <= grid_max:               # validate new coordinates are within boundaries
                    if any(coord == [position[0] + m, position[1] + n] for coord in obstacle_list):     # Validate new coordiantes do not contain obsticles
                        print("Robot would hit obsical. Try Again")
                        print("position is still: ", position)
                        return position, False
                    else:
                        position[0] += m                        
                        position[1] += n                         # update robot position
                        if position == destination:
                            return position, True
                        else:
                            return position, True
                else:
                    print("robot would be out of boundaries, Try again")
                    print("position is still: ", position)
                    return position, False
            else:
                print("add correct numerical values for movement, Try again")
                print("position is still: ", position)
                return position, False
        else:
            print("input valid position, Try again")
            print("position is still: ", position)
            return position, False
    else:
        print("add the correct amount of numerical values for position, Try again")
        print("position is still: ", position)
        return position, False


# Robot Movement and Grid Update
def move_rob(m, n):
    global trail
    new_position, state = movement_func(position, m, n)
    if state == True:
        trail.append(tuple(new_position))
        if new_position == destination:
            plot_grid(destination, short_path=None, trail=trail)
            print("WOOOOOOOO, Well done. You reached the destination")



# User Input Function
def begin_game():
    direction = ""
    global position
    global trail
    grid_size_input()               # ask user to input nxn grid size
    rand_obsticles()                # ask user to input how many obsticals grid contains
    plot_grid(position)
    trail = [(0,0)]             
    print("Awaiting Input, press either(w,a,s,d,q)")
    while direction != "q":
        direction = input("which direction? ")      # repeatedly ask user for movement input
        if direction == "q":
            position = [0,0]
            break
        elif direction not in ("a","w","s","d"):    # validate movement input
            print("Input Invalid")
        else:
            if direction == "w":                 # move robot accordding to movement input and display the updated grid
                move_rob(0,-1)
                if position == destination:
                    position = [0,0]
                    return
                else: 
                    plot_grid(position, None, trail=trail)
                    print("——" * grid_max + "—")
            elif direction == "a":
                move_rob(-1,0)
                if position == destination:
                    position = [0,0]
                    return
                else: 
                    plot_grid(position, None, trail=trail)
                    print("——" * grid_max + "—")
            elif direction == "s":
                move_rob(0,1)
                if position == destination:
                    position = [0,0]
                    return
                else:
                    plot_grid(position, None, trail=trail)
                    print("——" * grid_max + "—")
            elif direction == "d":
                move_rob(1,0)
                if position == destination:
                    position = [0,0]
                    return
                else:
                    plot_grid(position, None, trail=trail)
                    print("——" * grid_max + "—")
    position = [0,0]
    print("Program Stopped")                    # continue until destination is reached or user input is quit


# Inputting scale of obsticles Function
def rand_obsticles():
    global obstacle_list
    rand_obstacle_list = []
    x_1 = ""
    count = 0
    x_1 = input("How many random obsticles would you like? ")       # ask user to input how many obsticals grid contains 
    if x_1.isdigit() == True:                                       # Valdate users input 
        x_1 = int(x_1)        
        if abs(x_1) == x_1:
            if x_1 <= (grid_max+1)**2 - 2:
                if x_1 != 0:
                    while count < x_1:
                        obsticals = [random.randint(0,grid_max), random.randint(0, grid_max)]       # randomly generate coordinates 
                        if obsticals == destination:                                                # reject objects that: 
                            continue                                                                # the destination
                        elif obsticals == position:
                            continue                                                                # the starting position
                        elif obsticals in rand_obstacle_list:                                       # already an obsticle
                            continue
                        else:
                            rand_obstacle_list.append(obsticals)
                            obstacle_list = rand_obstacle_list                          # store coordinated in obsticle list
                            count += 1                                                  # continues  until the requested number of obsticles is created
                        
                else:
                    print("Come on, Make it a little harder than that.")
                    rand_obsticles()
            else:
                print("Too many obsticals for grid, Try again")
                rand_obsticles()
        else: 
            print("provide positive integer, Try again")
            rand_obsticles()         
    else:
        print("provide positive integer, Try again")
        rand_obsticles() 
        

# Inputting grid size Function
def grid_size_input():
    global grid_max
    global destination
    x_2 = ""
    x_2 = input("What value (n) would you like for an nxn grid? ")
    if x_2.isdigit() == True: 
        x_2 = int(x_2)
        if x_2 > 1:
            if abs(x_2) == x_2:
                grid_max = x_2 - 1
                destination = [grid_max, grid_max]
                return 
            else:
                print("provide positive integer, Try again")
                grid_size_input()
        else:
            print("provide positive integer more then 1 , Try again")
            grid_size_input()
    else:
        print("provide positive integer, Try again")
        grid_size_input()

# BFS finding shortest path 
def bfs():
    path = []
    visited = {(0, 0)}                  # Visited set with starting position
    parent = {}                        
    coords = queue.Queue()
    coords.put([0,0])                   # Queue set with starting position
    add = ""

    while not coords.empty():           # While queue isn't empty
        add = coords.get()              # Remove oldest coordinate from queue, FIFO
        if add == destination:
            break                       # Stop searching when destination is reached
        else:
            for moves in directions:
                new_pos = []
                for i in range(2):
                    coord = add[i] + moves[i]                                       # calculate all 4 neighbours of a cell
                    new_pos.append(coord)
                if 0 <= new_pos[0] <= grid_max and 0 <= new_pos[1] <= grid_max: 
                    if not any(obst == new_pos for obst in obstacle_list):          
                        if tuple(new_pos) not in visited:                           # check neighbours against boundaries, obsticals and if previously visited
                            visited.add(tuple(new_pos))                             # if valid, add neighbour to visited
                            coords.put(new_pos)                                     # if valid, add neighbour to queue
                            parent[tuple(new_pos)] = tuple(add)                     # if valid, add neighbour to parent
                            neighbours.append(new_pos)

    if add != destination:  
        print("No path to destination is possible")         # retrurn error message if destination cannot be reached
        return [], False

    path = [tuple(destination)]             # start from destination to work backwards
    current = path[-1]                      
    while current != (0,0):
        current = parent[current]           # follow path back to starting position through parents
        path.append(current)  
    path.reverse()                          # reverse path to get correct order
    return path, True                       # return shortest path and success

def begin_robot():
    global position
    global path
    user_input_YN = ""
    user_input_AB = ""
    grid_size_input()                                   # ask user to input nxn grid size
    rand_obsticles()                                    # ask user to input how many obsticals grid contains
    plot_grid(position)
    print("Would you like the Robot to continue?")      
    user_input_YN = input("Y/N? ")
    if user_input_YN not in ("n", "N", "y", "Y"):
        print("Please give valid Input")
    elif user_input_YN in ("y", "Y"):
        start_time = time.time()                        # start timer
        short_path, success  = bfs()                    # run bfs to calculate shortest path with no movement costs
        end_time = time.time()                          # end timer
        if success == False:                            # checks wether successful path was found
            return
        else:                
            print("Time Elapsed: ", end_time-start_time)    # prints time elapsed to find shortest path
            print("Path Found. WooHoo! Would you like the robot to: \n A: Take You Through the path. \n or \n B: Show you the finished path.")
            user_input_AB = input("A/B? ")
            if user_input_AB not in ("A", "a", "B", "b"):
                print("Please give valid Input")
            elif user_input_AB in ("A", "a"): 
                trail = []
                for step in short_path:

                    position = step
                    trail.append(step)
                    plot_grid(position, short_path=None, trail=trail)         # Print grid for every step robot takes 
                    print("——" * grid_max + "—")
                    time.sleep(0.75)
                    
                position = [0,0]
            else:
                position = destination
                plot_grid(position, short_path, trail=None)             # Just prints finished path

                position = [0,0]
    else:
        print("Program Stopped")     
        position = [0,0]                 


def begin_program():
    user_input_12 = ""
    print("Would You like to: \n 1: Navigate the grid yourself \n or \n 2: Let the program navigate the grid")
    user_input_12 = input("1 or 2? ")
    if user_input_12 not in ("1", "2"):
        print("Please give valid Input")
    elif user_input_12 == "1":
        begin_game()
    else:
        begin_robot()

#%% Begin Program


if __name__ == "__main__":
    begin_program()

    

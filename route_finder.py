from sys import argv
import copy

# Function to calculate the cost of a cell based on its coordinates
def cost_calc(coordinates, field, costs):
    rows = len(field)
    columns = len(field[0])
    row, column = coordinates

    # Helper function to check if a cell is valid and has a value of '0' (sinkhole)
    def is_valid_and_zero(r, c):
        return 0 <= r < rows and 0 <= c < columns and field[r][c] == '0'

    # Check for direct neighbors (vertical/horizontal)
    direct_neighbors = (is_valid_and_zero(row, column + 1) or
                        is_valid_and_zero(row + 1, column) or
                        is_valid_and_zero(row, column - 1) or
                        is_valid_and_zero(row - 1, column))
    
    # Check for diagonal neighbors
    diagonal_neighbors = (is_valid_and_zero(row + 1, column + 1) or
                          is_valid_and_zero(row - 1, column + 1) or
                          is_valid_and_zero(row - 1, column - 1) or
                          is_valid_and_zero(row + 1, column - 1))
                          
    # Determine the cost based on the neighbors priority
    if direct_neighbors:
        cost = costs[2]
    elif diagonal_neighbors:
        cost = costs[1]
    else:
        cost = costs[0]
        
    return int(cost)

# Function to find the cheapest route through the field using recursive DFS
def route_finder(field, costs):
    rows = len(field)
    cols = len(field[0])

    # Using lists to overcome inner function scope modifications (avoiding strict global variables)
    best_cost = [float('inf')]
    best_route = []

    # List of possible directions (Right, Up, Down, Left as specified)
    directions = ((0, 1), (-1, 0), (1, 0), (0, -1))

    # Recursive function to navigate through the field depth-first
    def navigator(r, c, current_cost, route, temp_field):
        # Base Case: If the route reaches the rightmost position, evaluate cost
        if c == cols - 1:
            if current_cost < best_cost[0]:
                best_cost[0] = current_cost
                best_route.clear()
                best_route.extend(route)
            return

        # Explore all possible directions (Right, Up, Down, Left)
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            
            # Helper logic inherently checked
            if 0 <= nr < rows and 0 <= nc < cols and temp_field[nr][nc] == '1':
                cell_cost = cost_calc((nr, nc), field, costs)
                new_cost = current_cost + cell_cost

                # Pruning step: Go back if current cost exceeds last minimum cost
                if new_cost < best_cost[0]:
                    temp_field[nr][nc] = 'X'  # Mark the cell as visited
                    route.append((nr, nc))
                    
                    navigator(nr, nc, new_cost, route, temp_field) # Recursive call
                    
                    # Backtrack if no valid path is found or after exploring
                    route.pop()
                    temp_field[nr][nc] = '1'

    # Loop through each row specifically testing the leftmost columns first
    for i in range(rows):
        if field[i][0] == '1':
            initial_cost = cost_calc((i, 0), field, costs)
            
            temp_field = copy.deepcopy(field)
            temp_field[i][0] = 'X'  # Start the route
            
            navigator(i, 0, initial_cost, [(i, 0)], temp_field)

    return best_route, (best_cost[0] if best_route else 0)

# Function to write the final route and cost to an output file
def route_writer(field, final_route, final_cost):
    output_file = open(argv[2], 'w')  # Open the output file

    if not final_route:
        output_file.write('There is no possible route!')
        output_file.close()
        return

    for r, c in final_route:
        field[r][c] = 'X'  # Mark the route on the field

    output_file.write(f'Cost of the route: {final_cost}')
    for row in field:
        output_file.write('\n')
        output_file.write(" ".join(row))  # Write the updated field
        
    output_file.close()

# Main function to read input, process the field, and find the route
def main():
    if len(argv) != 3:
        return
        
    input_file = open(argv[1], 'r')  # Open the input file
    costs = input_file.readline().split()  # Read the costs
    lines = input_file.readlines()
    input_file.close()
    
    field = []
    for i in lines:
        if i.strip():
            field.append(i.strip().replace('\n', '').split())  # Parse the field
            
    final_route, final_cost = route_finder(field, costs)  # Find the route
    route_writer(field, final_route, final_cost)  # Write the route to the output file

if __name__ == '__main__':
    main()

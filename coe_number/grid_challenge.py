def grid_challenge(grid):
    # Sort each row
    sorted_grid = []
    for row in grid:
        sorted_grid.append("".join(sorted(row)))
    
    # Check if columns are sorted
    for col in range(len(sorted_grid[0])):
        for row in range(1, len(sorted_grid)):
            if sorted_grid[row][col] < sorted_grid[row-1][col]:
                return "NO"
    
    return "YES"

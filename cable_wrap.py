def find_cable_path(grid, n, m):
    cable_cells = []
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 'C':
                cable_cells.append((i, j))
    
    if not cable_cells:
        return []
    
    start = None
    for i, j in cable_cells:
        if i == 0 or i == n-1 or j == 0 or j == m-1:
            start = (i, j)
            break
    
    if not start:
        return []
    
    path = [start]
    visited = {start}
    current = start
    
    while True:
        i, j = current
        found_next = False
        
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ni, nj = i + di, j + dj
            if 0 <= ni < n and 0 <= nj < m:
                if (ni, nj) not in visited and grid[ni][nj] == 'C':
                    path.append((ni, nj))
                    visited.add((ni, nj))
                    current = (ni, nj)
                    found_next = True
                    break
        
        if not found_next:
            break
    
    return path

def find_rod_segments(grid, n, m):
    visited = [[False] * m for _ in range(n)]
    segments = []
    
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 'R' and not visited[i][j]:
                segment = []
                
                if j + 1 < m and grid[i][j+1] == 'R':
                    k = j
                    while k < m and grid[i][k] == 'R':
                        segment.append((i, k))
                        visited[i][k] = True
                        k += 1
                elif i + 1 < n and grid[i+1][j] == 'R':
                    k = i
                    while k < n and grid[k][j] == 'R':
                        segment.append((k, j))
                        visited[k][j] = True
                        k += 1
                else:
                    segment.append((i, j))
                    visited[i][j] = True
                
                if segment:
                    segments.append(segment)
    
    return segments

def get_intersections(cable_path, rod_segment, grid):
    intersections = []
    rod_set = set(rod_segment)
    
    for cell in cable_path:
        if cell in rod_set:
            intersections.append(cell)
    
    return intersections

def calculate_winding(cable_path, rod_segment, grid, intersections):
    if not intersections:
        return 0
    
    winding = 0
    
    for idx, cell in enumerate(intersections):
        i, j = cell
        
        if idx == 0:
            prev_side = None
        else:
            prev_side = current_side
        
        cable_idx = cable_path.index(cell)
        
        if cable_idx > 0 and cable_idx < len(cable_path) - 1:
            prev_cell = cable_path[cable_idx - 1]
            next_cell = cable_path[cable_idx + 1]
            
            rod_horizontal = any(r[0] == i and r[1] != j for r in rod_segment)
            
            if rod_horizontal:
                if prev_cell[0] < i and next_cell[0] > i:
                    current_side = 'top_to_bottom'
                elif prev_cell[0] > i and next_cell[0] < i:
                    current_side = 'bottom_to_top'
                else:
                    current_side = None
            else:
                if prev_cell[1] < j and next_cell[1] > j:
                    current_side = 'left_to_right'
                elif prev_cell[1] > j and next_cell[1] < j:
                    current_side = 'right_to_left'
                else:
                    current_side = None
            
            if current_side:
                if grid[i][j] == 'R':
                    winding += 1
                else:
                    winding -= 1
    
    return abs(winding)

def solve():
    n, m = map(int, input().split())
    grid = []
    for _ in range(n):
        row = input().split()
        grid.append(row)
    
    cable_path = find_cable_path(grid, n, m)
    rod_segments = find_rod_segments(grid, n, m)
    
    if not cable_path or not rod_segments:
        print(0)
        return
    
    total_switches = 0
    
    for rod_segment in rod_segments:
        intersections = get_intersections(cable_path, rod_segment, grid)
        
        if intersections:
            crossing_sum = 0
            for cell in intersections:
                i, j = cell
                if grid[i][j] == 'R':
                    crossing_sum += 1
                else:
                    crossing_sum -= 1
            
            switches_needed = abs(crossing_sum) // 2
            total_switches += switches_needed
    
    print(total_switches)

solve()

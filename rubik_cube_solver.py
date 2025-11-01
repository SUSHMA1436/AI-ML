def rotate_face_clockwise(face):
    n = len(face)
    rotated = [['' for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            rotated[j][n-1-i] = face[i][j]
    return rotated

def rotate_face_counterclockwise(face):
    n = len(face)
    rotated = [['' for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            rotated[n-1-j][i] = face[i][j]
    return rotated

def turn_left(cube):
    n = len(cube[0])
    new_cube = [face[:] for face in cube]
    
    temp = [row[:] for row in new_cube[3]]
    new_cube[3] = [row[:] for row in new_cube[4]]
    new_cube[4] = [row[:] for row in new_cube[1]]
    new_cube[1] = [row[:] for row in new_cube[5]]
    new_cube[5] = temp
    
    new_cube[2] = rotate_face_clockwise(new_cube[2])
    new_cube[0] = rotate_face_counterclockwise(new_cube[0])
    
    return new_cube

def turn_right(cube):
    n = len(cube[0])
    new_cube = [face[:] for face in cube]
    
    temp = [row[:] for row in new_cube[3]]
    new_cube[3] = [row[:] for row in new_cube[5]]
    new_cube[5] = [row[:] for row in new_cube[1]]
    new_cube[1] = [row[:] for row in new_cube[4]]
    new_cube[4] = temp
    
    new_cube[2] = rotate_face_counterclockwise(new_cube[2])
    new_cube[0] = rotate_face_clockwise(new_cube[0])
    
    return new_cube

def rotate_front(cube):
    n = len(cube[0])
    new_cube = [face[:] for face in cube]
    
    temp = [row[:] for row in new_cube[3]]
    new_cube[3] = [new_cube[0][i][:] for i in range(n)]
    new_cube[0] = [new_cube[1][n-1-i][:] for i in range(n)]
    new_cube[1] = [new_cube[2][i][:] for i in range(n)]
    new_cube[2] = [temp[n-1-i][:] for i in range(n)]
    
    new_cube[4] = rotate_face_clockwise(new_cube[4])
    new_cube[5] = rotate_face_counterclockwise(new_cube[5])
    
    return new_cube

def rotate_back(cube):
    n = len(cube[0])
    new_cube = [face[:] for face in cube]
    
    temp = [row[:] for row in new_cube[3]]
    new_cube[3] = [new_cube[2][n-1-i][:] for i in range(n)]
    new_cube[2] = [new_cube[1][i][:] for i in range(n)]
    new_cube[1] = [new_cube[0][n-1-i][:] for i in range(n)]
    new_cube[0] = [temp[i][:] for i in range(n)]
    
    new_cube[4] = rotate_face_counterclockwise(new_cube[4])
    new_cube[5] = rotate_face_clockwise(new_cube[5])
    
    return new_cube

def rotate_left(cube):
    n = len(cube[0])
    new_cube = [face[:] for face in cube]
    
    for i in range(n):
        temp = new_cube[2][i][0]
        new_cube[2][i][0] = new_cube[5][i][0]
        new_cube[5][i][0] = new_cube[0][i][0]
        new_cube[0][i][0] = new_cube[4][i][0]
        new_cube[4][i][0] = temp
    
    new_cube[3] = rotate_face_counterclockwise(new_cube[3])
    new_cube[1] = rotate_face_clockwise(new_cube[1])
    
    return new_cube

def rotate_right(cube):
    n = len(cube[0])
    new_cube = [face[:] for face in cube]
    
    for i in range(n):
        temp = new_cube[2][i][n-1]
        new_cube[2][i][n-1] = new_cube[4][i][n-1]
        new_cube[4][i][n-1] = new_cube[0][i][n-1]
        new_cube[0][i][n-1] = new_cube[5][i][n-1]
        new_cube[5][i][n-1] = temp
    
    new_cube[3] = rotate_face_clockwise(new_cube[3])
    new_cube[1] = rotate_face_counterclockwise(new_cube[1])
    
    return new_cube

def move_row_col(cube, side, idx, direction):
    n = len(cube[0])
    new_cube = [face[:] for face in cube]
    idx -= 1
    
    face_map = {'base': 0, 'back': 1, 'top': 2, 'front': 3, 'left': 4, 'right': 5}
    face_idx = face_map[side]
    
    if direction == 'left':
        temp = new_cube[face_idx][idx][0]
        for j in range(n-1):
            new_cube[face_idx][idx][j] = new_cube[face_idx][idx][j+1]
        new_cube[face_idx][idx][n-1] = temp
    elif direction == 'right':
        temp = new_cube[face_idx][idx][n-1]
        for j in range(n-1, 0, -1):
            new_cube[face_idx][idx][j] = new_cube[face_idx][idx][j-1]
        new_cube[face_idx][idx][0] = temp
    elif direction == 'up':
        temp = new_cube[face_idx][0][idx]
        for i in range(n-1):
            new_cube[face_idx][i][idx] = new_cube[face_idx][i+1][idx]
        new_cube[face_idx][n-1][idx] = temp
    elif direction == 'down':
        temp = new_cube[face_idx][n-1][idx]
        for i in range(n-1, 0, -1):
            new_cube[face_idx][i][idx] = new_cube[face_idx][i-1][idx]
        new_cube[face_idx][0][idx] = temp
    
    return new_cube

def execute_instruction(cube, instruction):
    parts = instruction.strip().split()
    
    if instruction == 'turn left':
        return turn_left(cube)
    elif instruction == 'turn right':
        return turn_right(cube)
    elif instruction == 'rotate front':
        return rotate_front(cube)
    elif instruction == 'rotate back':
        return rotate_back(cube)
    elif instruction == 'rotate left':
        return rotate_left(cube)
    elif instruction == 'rotate right':
        return rotate_right(cube)
    else:
        side = parts[0]
        idx = int(parts[1])
        direction = parts[2]
        return move_row_col(cube, side, idx, direction)

def is_face_solved(face):
    if not face:
        return False
    color = face[0][0]
    for row in face:
        for cell in row:
            if cell != color:
                return False
    return True

def check_any_face_solved(cube):
    for i, face in enumerate(cube):
        if is_face_solved(face):
            return True
    return False

def copy_cube(cube):
    return [[row[:] for row in face] for face in cube]

def find_faulty_and_extra(cube, instructions):
    n = len(cube[0])
    
    for skip_idx in range(len(instructions)):
        test_cube = copy_cube(cube)
        for i, inst in enumerate(instructions):
            if i != skip_idx:
                test_cube = execute_instruction(test_cube, inst)
        
        if check_any_face_solved(test_cube):
            return None, instructions[skip_idx]
    
    for face_idx in range(6):
        for i in range(n):
            for j in range(n):
                original_color = cube[face_idx][i][j]
                
                colors = set()
                for face in cube:
                    for row in face:
                        for cell in row:
                            colors.add(cell)
                
                for new_color in colors:
                    if new_color == original_color:
                        continue
                    
                    test_cube = copy_cube(cube)
                    test_cube[face_idx][i][j] = new_color
                    
                    for skip_idx in range(len(instructions)):
                        test_cube2 = copy_cube(test_cube)
                        for k, inst in enumerate(instructions):
                            if k != skip_idx:
                                test_cube2 = execute_instruction(test_cube2, inst)
                        
                        if check_any_face_solved(test_cube2):
                            return (face_idx, i, j, original_color, new_color), instructions[skip_idx]
    
    return None, None

def main():
    line = input().split()
    n = int(line[0])
    k = int(line[1])
    
    cube = []
    for face_num in range(6):
        face = []
        for i in range(n):
            row = input().split()
            face.append(row)
        cube.append(face)
    
    instructions = []
    for _ in range(k):
        instructions.append(input().strip())
    
    faulty_info, extra_instruction = find_faulty_and_extra(cube, instructions)
    
    if faulty_info is None and extra_instruction is None:
        print("Not Possible")
    elif faulty_info is None:
        print(extra_instruction)
    else:
        print("Faulty")
        print(extra_instruction)

if __name__ == "__main__":
    main()

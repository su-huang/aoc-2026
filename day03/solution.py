DIRS = [[0,1], [1,1], [1,0]]

def get_coords(input):
    coords_set = set()
    coords_list = []

    input_list = input.strip().splitlines()
    for i in range(len(input_list)):
        for j in range(len(input_list[0])):
            if input_list[i][j] == '#': 
                coords_set.add((i,j))

    return coords_set, len(input_list), len(input_list[0])

def part1(input): 
    coords_set, rows, cols = get_coords(input)
    ans = 0 
    coords_list = sorted(coords_set)

    for coord in coords_list:
        count = 1
        while coord[0] + count < rows and coord[1] + count < cols:
            possible = True 
            for dir in DIRS:
                if not (coord[0] + count * dir[0], coord[1] + count * dir[1]) in coords_set:
                    possible = False 
                    break 

            if possible: 
                ans += 1
            
            count += 1 

    return ans 

def part2(input):
    coords_set, rows, cols = get_coords(input)
    ans = 0
    coords_list = sorted(coords_set)
    visited = set()

    for i in range(len(coords_list)):
        coord_a = coords_list[i]

        for j in range(i+1, len(coords_list)):
            coord_b = coords_list[j]
            dx = coord_b[0] - coord_a[0]
            dy = coord_b[1] - coord_a[1]

            coord_c = (coord_b[0] - dy, coord_b[1] + dx)
            coord_d = (coord_a[0] - dy, coord_a[1] + dx)

            if coord_c in coords_set and coord_d in coords_set:
                sorted_square = tuple(sorted([coord_a, coord_b, coord_c, coord_d]))
                if not sorted_square in visited:
                    ans += 1
                    visited.add(sorted_square)

    return ans 

if __name__ == "__main__": 
    with open("input.txt", "r", encoding="utf-8") as file:
        input = file.read() 

    print(f"part1: {part1(input)}")
    print(f"part2: {part2(input)}")

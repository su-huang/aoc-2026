DIRS = [[0,1], [1,1], [1,0]]

def get_coords(input):
    coords_set = set()
    coords_list = []

    input_list = input.strip().splitlines()
    for i in range(len(input_list)):
        for j in range(len(input_list[0])):
            if input_list[i][j] == '#': 
                coords_set.add((i,j))
                coords_list.append((i,j))

    return coords_set, coords_list , len(input_list), len(input_list[0])

def part1(input): 
    ans = 0 
    coords_set, coords_list, rows, cols = get_coords(input)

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

if __name__ == "__main__": 
    with open("input.txt", "r", encoding="utf-8") as file:
        input = file.read() 

    print(f"part1: {part1(input)}")

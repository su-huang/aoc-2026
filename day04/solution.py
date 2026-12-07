def get_solution(barcode): 
    for n in range(1, len(barcode)+1): 
        cur_list = [None] * n 
        good = True 

        for i in range(len(barcode)):
            if barcode[i] == "?":
                continue 

            if not cur_list[i % n]:
                cur_list[i % n] = barcode[i]
            elif not cur_list[i % n] == barcode[i]: 
                good = False 
                break 

        if good:  
            return n 

def part1(input):
    ans = 0 
    for barcode in input.strip().splitlines():
        ans += get_solution(barcode) 
            
    return ans 

def part2(input):
    return get_solution("".join(input.strip().splitlines()))

if __name__ == "__main__":
    with open("input.txt", mode="r", encoding="utf-8") as file:
        input = file.read() 

    print(f"part1: {part1(input)}")
    print(f"part2: {part2(input)}")
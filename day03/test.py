import textwrap
from solution import part1

PART1_INPUT_ANS = {
    """
    #...#
    .....
    .....
    .....
    #...#
    """: 1,
    """
    .#..#
    .....
    .....
    .#..#
    .....
    """: 1,
    """
    .....
    .....
    .##..
    .##..
    .....
    """: 1,
    """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """: 1,
    """
    #..#
    .##.
    .##.
    #..#
    """: 2,
    """
    #...#
    .....
    ..#.#
    .....
    #.#.#
    """: 2,
    """
    #...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#
    """: 2, 
    """
    .##..
    .##.#
    .....
    #.##.
    ..##.
    """: 2,
    """
    #.#.#
    .....
    #.#.#
    .....
    #.#.#
    """: 5,
    """
    #####
    #####
    #####
    #####
    #####
    """: 30}

def run_test():
    for input, ans in PART1_INPUT_ANS.items():
        my_ans = part1(textwrap.dedent(input).strip())
        assert my_ans == ans, f"part1 failed. expected {ans}, got {my_ans} for {input}"

    print("tests passed")

if __name__ == "__main__":
    run_test()
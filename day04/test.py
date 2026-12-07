import textwrap
from solution import part1, part2

PART1_INPUT_ANS = {
    """
    rgbrgbrgbr
    ?rv
    o??v???y
    ??bg?v??
    ??b?????
    ???
    """: 16}

PART2_INPUT_ANS = {
    """
    rro??
    ?g
    ?g???
    ??r?????
    ??g?
    ??
    yy?v?o
    ???v
    b?g??
    ?y??v?or
    ????r?o
    ??
    ?????
    ?r??v?r
    """: 16}

def run_test():
    for input, ans in PART1_INPUT_ANS.items():
        my_ans = part1(textwrap.dedent(input).strip())
        assert my_ans == ans, f"part1 failed. expected {ans}, got {my_ans} for {input}"

    for input, ans in PART2_INPUT_ANS.items():
        my_ans = part2(textwrap.dedent(input).strip())
        assert my_ans == ans, f"part2 failed. expected {ans}, got {my_ans} for {input}"

    print("tests passed")

if __name__ == "__main__":
    run_test()
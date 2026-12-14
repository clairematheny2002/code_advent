from pathlib import Path

# Each line of text in the list represents a single barcode. Barcodes consist of an ordered list of any of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v).
# However, none of the barcodes are in good condition, and parts of the barcodes can't be read at all; whenever a color can't be determined, a question mark (?) is given instead.
# For example:

# rgbrgbrgbr -> 3 (rgb)
# ?rv -> 1 (vr)
# o??v???y -> 5 (oXyvX)
# ??bg?v?? -> 
# ??b?????
# ???

# ORDERED r, o, y, g, b, v
# ? is wildcard 

# So, to produce the barcode rgbrgbrgbr, you could provide the printer with the instructions rgbrgbrgbr, 
# but that would be more expensive than necessary. Instead, you'll need to give it the shortest sequence of instructions possible.
# If you provide the printer with merely rgb, then it will repeat that sequence until the correct length is reached, 
# producing exactly the desired output of rgbrgbrgbr (the final gb or any future rgbs are cut off automatically).
# So, the fewest instructions you could give the barcode printer to produce rgbrgbrgbr is 3.

# ? dont matter. goal: get shortest sequence to repeat 
# lets go brute force:
    # for every ? - consider every option - 




def load_input(path: Path):
    two_d_list = []
    list_of_lines = path.read_text().splitlines()
    return list_of_lines

def solve_part_one(input_list: list[str]) -> int:
    lowest_num = float("inf")
    running_total = 0

    for line in input_list:
        perms = find_all_permeations(line, [])


    return lowest_num

def find_all_permeations(barcode: str, perms: list[str]) -> list[str]:
    if "?" in barcode:
        barcode =
        for letter in barcode:
            if letter == "?":
                replace_with 
    else:
        return 

def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    input_list = load_input(input_path)
    print(solve_part_one(input_list))

if __name__ == "__main__":
     main()

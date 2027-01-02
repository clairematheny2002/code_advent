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
    list_of_lines = path.read_text().splitlines()
    return list_of_lines

def solve_part_one(input_list: list[str]) -> int:
    running_total = 0


    for line in input_list:
        #find all perms for rg??
            # rgr?
            # rgo?
        permeations = find_all_permeations(line)
        lowest_low = len(line)
        for perm in permeations:
            for i in range(1, (len(perm))):
                #pattern is built from start to i 
                pattern = perm[:i]
                #calculate number of repitions that would make up entire string from the length of the pattern
                repititions = len(perm) // i + 1

                # if the pattern * num of rep is equal to the og string - we found it 
                if (pattern * repititions)[:len(perm)]== perm:
                    smallest_length = len(pattern)
                    if smallest_length < lowest_low:
                        lowest_low = smallest_length
        running_total += lowest_low

    return running_total

def solve_part_two(input_list: list[str]) -> int:
    running_total = 0
    string = ''
    for line in input_list:
        string += line

    permeations = find_all_permeations(string)
    lowest_low = len(string)
    for perm in permeations:
        for i in range(1, (len(perm))):
            #pattern is built from start to i 
            pattern = perm[:i]
            #calculate number of repitions that would make up entire string from the length of the pattern
            repititions = len(perm) // i + 1

            # if the pattern * num of rep is equal to the og string - we found it 
            if (pattern * repititions)[:len(perm)]== perm:
                smallest_length = len(pattern)
                if smallest_length < lowest_low:
                    lowest_low = smallest_length
    running_total += lowest_low

    return running_total

def find_all_permeations(barcode: str) -> list[str]:
    permutations = []
    options = "roygbv"
    barcode_list = list(barcode)
    if barcode and "?" in barcode_list:
        for idx, letter in enumerate(barcode_list):
            if letter == "?":
                for replacement_letter in options:
                    barcode_list[idx] = replacement_letter
                    permutations.extend(
                        find_all_permeations("".join(barcode_list))
                    ) #extend unpacks a list and adds all values to the end of a list
                return permutations
    else:
        if barcode:
            return [barcode]
        else:
            return []
        

def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    input_list = load_input(input_path)
    print(solve_part_two(input_list))

if __name__ == "__main__":
     main()

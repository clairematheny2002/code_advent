from pathlib import Path
from collections import Counter
#roygbv

def load_input(path: Path) -> list[str]:
    input = list(path.read_text())
    return input

def calculate_distance(curr_letter: str, next_letter: str) -> int:
    roygbv = "roygbv"
    next_index = roygbv.find(next_letter)
    curr_index = roygbv.find(curr_letter)
    if next_index <= curr_index:
        distance_to_move = len(roygbv) - (curr_index - next_index)
    else:
        distance_to_move = next_index - curr_index
    return distance_to_move


def find_next_step(freq_map: Counter, curr_letter: str, running_distance: str) -> tuple[str]:
    max_dist = 0
    max_dist_letter = None
    for next_letter_candidate, frequency in freq_map.items():
        if frequency > 0:
            potential_distance = calculate_distance(curr_letter, next_letter_candidate)
            if potential_distance > max_dist:
                max_dist = potential_distance
                max_dist_letter = next_letter_candidate

    if max_dist_letter is None:
        return
        
    running_distance += max_dist
    freq_map[max_dist_letter] = freq_map[max_dist_letter] - 1
    curr_letter = max_dist_letter
    return freq_map, curr_letter, running_distance

def solve_part_one(input_list: list[str]) -> None:
    # need to skip to next in order of list in roygbv
    roygbv = "roygbv"
    curr_letter = "r"
    running_distance = 0
    for char in input_list:
        running_distance += calculate_distance(curr_letter, char)
        curr_letter = char
    return running_distance

def solve_part_two(input_list: list[int]) -> None:
    roygbv = "roygbv" #012345
    curr_letter = "r"

    running_distance = 0
    freq_map = Counter(input_list) #({r: 10, g: X})

    while True:
        result = find_next_step(freq_map, curr_letter, running_distance) 
        if result is not None:
            freq_map, curr_letter, running_distance = result
        else:
            break

    return running_distance


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    input_list = load_input(input_path)
    print(solve_part_one(input_list))
    print(solve_part_two(input_list))


if __name__ == "__main__":
    main()

        




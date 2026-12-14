from collections import Counter
from pathlib import Path

def load_numbers(path: Path) -> list[int]:
    list = []
    for line in path.read_text().splitlines():
        if line.strip() != "":
            line = line.replace(",", "")
            list.append(int(line.strip()))
    return list
    

def find_three_most_common(numbers: Counter):
    #task: find most common three ints and then multiply them
    top_three = numbers.most_common(3)
    most_common = top_three[0][0] * top_three[1][0] * top_three[2][0]
    
    return most_common
def find_three_least_common(numbers: Counter):
        #task: find least common three ints and then multiply them
        least_three = numbers.most_common()[:-4:-1]
        least_common = least_three[0][0] * least_three[1][0] * least_three[2][0]
        return least_common

def solve(numbers: list) -> list[int]:
    numbers_counter = Counter(numbers)
    return [find_three_most_common(numbers_counter), find_three_least_common(numbers_counter)]

def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    input_list = load_numbers(input_path)
    print(solve(input_list))

if __name__ == "__main__":
     main()

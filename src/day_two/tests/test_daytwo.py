from day_two.src.main import calculate_distance, load_input, find_next_step, solve_part_one, solve_part_two
from pathlib import Path
from collections import Counter

def test_calculate_distance():
    #ROYGBV
    distance = calculate_distance("r", "r")
    assert distance == 6

    distance = calculate_distance("r", "o")
    assert distance == 1

    distance = calculate_distance("r", "v")
    assert distance == 5

    distance = calculate_distance("v", "r")
    assert distance == 1

    distance = calculate_distance("g", "y")
    assert distance == 5

def test_part_one():
    input_path = Path(__file__).parent.parent / "src" / "input.txt"
    input_list = load_input(input_path)
    assert solve_part_one(input_list) == 3714

def test_find_next_step():
    #rybryb
    freq_map = Counter({"r": 2, "o": 0, "g": 0, "b": 2, "y": 2, "v": 0})
    curr_letter = "r"

    running_distance = 0
    freq_map, curr_letter, running_distance = find_next_step(freq_map, curr_letter, running_distance)
    assert freq_map == Counter({"r": 1, "o": 0, "g": 0, "b": 2, "y": 2, "v": 0})
    assert curr_letter == "r"
    assert running_distance == 6

    freq_map, curr_letter, running_distance = find_next_step(freq_map, curr_letter, running_distance)
    assert freq_map == Counter({"r": 0, "o": 0, "g": 0, "b": 2, "y": 2, "v": 0})
    assert curr_letter == "r"
    assert running_distance == 12

    freq_map, curr_letter, running_distance = find_next_step(freq_map, curr_letter, running_distance)
    assert freq_map == Counter({"r": 0, "o": 0, "g": 0, "b": 1, "y": 2, "v": 0})
    assert curr_letter == "b"
    assert running_distance == 16

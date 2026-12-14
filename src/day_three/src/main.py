# The train comes to a stop in a large, misty forest. The Elves are here for petrichor, and they need the highest quality petrichor possible. The best petrichor comes from natural forests, but the Elves are having trouble remembering whether this part of the forest is natural or artificial.
# The local afforestation protocols call for trees in artificial forests to be somewhat evenly spaced, causing them to sometimes appear in predictable arrangements. Even if the forest has been left unattended for a while, these predictable arrangements can sometimes still be detected.
# That's where you come in. The Elves hand you a map of all of the trees in the area (your puzzle input).
# The map is a grid where each position either contains a 
# tree (#) or just ground (.). 
# Your job is to count the number of times that four trees occur exactly at the four corners of a grid-aligned square.
# For example, each of these small maps contains one square:
# #...#
# .....
# .....
# .....
# #...#


# definition of square = length == width 
# need a function that will find one square, replace with dots, iterate again until lno squares
# how to find a square:
    # parse input into 2d list [][][][]
    # [#...#].    # at [0][0] and [0][4]
    # [.....]
    # .....
    # .....
    # #...#       # at [4][0] and [4][4]

    # .#..#       # at [0][1] and [0][4]
    # .....
    # .....
    # .#..#       # at [3][1] and [3][4]
    # .....
    # if tree found at x,y - length square will have tree at [x][y + length], [x + length][y], and [x + length, y + length]
    # how to find every possible length square? 
        # keep list of all tree locations, then compare? o(n^2) - no 
            # each square could only be a square with other squares on its row - reduces chances by a lot 
from pathlib import Path

def load_input(path: Path) -> list[str]:
    two_d_list = []
    list_of_lines = path.read_text().splitlines()
    for line in list_of_lines:
        line.split()
        two_d_list.append(list(line))
    return two_d_list

def list_idx_of_tree_in_line(line:list[str]) -> list[int]:
    idxs = []
    for idx, candidate in enumerate(line):
        if candidate == "#":
            idxs.append(idx)
    return idxs

def find_length_candidates(idx, list_other_idxs):
    length_candidates = []
    for other_idx in list_other_idxs:
        if (idx - other_idx) != 0 and abs(idx - other_idx) not in length_candidates:
            length_candidates.append(abs(idx - other_idx))
    return length_candidates

def find_tree_coord(two_d_list: list[str]) -> list[tuple[int]]:
    list_of_coord = []

    for x_idx, x in enumerate(two_d_list):
        for y_idx, y in enumerate(two_d_list):
            if two_d_list[x_idx][y_idx] == "#":
                list_of_coord.append((x_idx, y_idx))
    return list_of_coord

    #x length to tree
    #y length to tree

    # x length = 3
    # y length = 1

    #. .#...
    #. ....#
    #. .....
    #. #....
    #. ...#.

    # curr = [0][1]
    # curr = [x][y]

    # top_right = [0 + 1][1 + 3], [0, 4]
    # top_right = [x + y_length][y + x_length]

    # bottom_left = [0 + 3][1 - 1], [3][0]
    # bottom_left = [x + x_length][y - y_length]

    #bottom_right = [0 + 3 + 1][1 - 1 + 3], [4][3]
    # bottom_right = [x + x_length + y_length][y - y_length + x_length]




def solve(two_d_list: list[str]) -> int:
    num_of_squares = 0
    x_length = len(two_d_list[0])
    y_length = len(two_d_list)
    for line_num, line in enumerate(two_d_list):
        if '#' in line: 
            idxs = list_idx_of_tree_in_line(line)
            #print("LINE: " + str(line))
            if (len(idxs) > 0):
                for idx in idxs:
                    potential_lengths = find_length_candidates(idx, idxs)
                    #print("POTENTIAL LENGTHS: " + str(potential_lengths))
                    for length in potential_lengths:
                        #print("POTENTIAL LENGTH: " + str(length))
                        if (idx + length) < x_length and (line_num + length) < y_length:
                            top_left = two_d_list[line_num][idx]
                            top_right = two_d_list[line_num][idx + length]
                            bottom_left = two_d_list[line_num + length][idx]
                            bottom_right = two_d_list[line_num + length][idx + length]
                            if top_left == '#' and top_right == '#' and bottom_left == '#' and bottom_right == '#':
                                #print("SQUARE FOUND. LINE_NUM: " + str(line_num) + ". IDX: " + str(idx) + ". LENGTH: " + str(length))
                                num_of_squares += 1
                                
        #print("NUM OF SQUARES IN LINE" + str(line) + ": " + str(num_of_squares))
    return num_of_squares

def solve_part_two(two_d_list: list[str]) -> int:
    num_of_trees = 0

    tree_coords = find_tree_coord(two_d_list)
    for coord in tree_coords:
        #print("CURR COORD: " + str(coord))
        x, y = coord
        for comparison_coord in tree_coords:
            if comparison_coord == coord:
                continue
            #print("COMPARISON COORD: " + str(comparison_coord))
            comparison_x, comparison_y = comparison_coord
            if x <= comparison_x and y <= comparison_y:
                x_length = comparison_x - x
                y_length = comparison_y - y

                # curr = [0][1]
                # curr = [x][y]
            
                # top_right = [0 + 1][1 + 3], [1, 4]
                top_right_x = x + x_length
                top_right_y = y + y_length
            
                # bottom_left = [0 + 3][1 - 1], [3][0]
                bottom_left_x = x + y_length
                bottom_left_y = y - x_length
            
                #bottom_right = [0 + 3 + 1][1 - 1 + 3], [4][3]
                bottom_right_x = x + y_length + x_length
                bottom_right_y = y - x_length + y_length

                top_right = (top_right_x, top_right_y)
                bottom_left = (bottom_left_x, bottom_left_y)
                bottom_right = (bottom_right_x, bottom_right_y)

                #print("X_LENGTH: " + str(x_length) + ". Y_LENGTH: " + str(y_length))
                #print("TOP_RIGHT = " + str(top_right) + ". TOP RIGHT IN COORD: " + str(top_right in tree_coords))
                #print("BOTTOM_LEFT = " + str(bottom_left) + ". BOTTOM LEFT IN COORD: " + str(bottom_left in tree_coords))
                #print("BOTTOM_RIGHT = " + str(bottom_right) + ". BOTTOM RIGHT IN COORD: " + str(bottom_right in tree_coords))

                if top_right == coord or bottom_left == coord or bottom_right == coord:
                    continue


                if top_right in tree_coords and bottom_left in tree_coords and bottom_right in tree_coords:
                    #print("TREE FOUND")
                    if y_length == 0:
                        continue
                    num_of_trees += 1
                



    return num_of_trees


def main() -> None:
    input_path = Path(__file__).with_name("input.txt")
    input_list = load_input(input_path)
    #print(solve(input_list))

    print(solve_part_two(input_list))



if __name__ == "__main__":
    main()

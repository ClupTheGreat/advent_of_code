# from advent_of_code_2026.square_rotation import x3, y3
# from PIL.ImageShow import XDGViewer
import math
from dotenv import load_dotenv
from aocd import get_data
from time import perf_counter

start = perf_counter()

load_dotenv()

data = get_data(day=3,year=2026)

split_data = data.split('\n')
forest_matrix = [list(x) for x in split_data]

# search for a tree, then check for the next closest tree, and use that as dimenions for a square
# then count that, and move ahead

total_squares = 0

# print(forest_matrix[140])
# print(len(forest_matrix[0][141]))

# def find_squares()

# for x, y_list in enumerate(forest_matrix):
#     for y, value in enumerate(y_list):
#         if value == "#":
#             # co-ord from the top left of the square
#             # print(x,y)
#             # now check for the next # at y co-ord
#             for side_size in range(y+1, len(y_list)):
#                 #gives the side of one size
#                 if forest_matrix[x][side_size] == '#':
#                     # print(x,y,side_size)
#                     side = side_size-y
#                     if x+side < len(forest_matrix):
#                         # print(x+side, side_size)
#                         if forest_matrix[x+side][side_size] == '#':
#                             if forest_matrix[x+side][side_size-side] == '#':
#                                 total_squares+=1

# for rotated squares

# forest_matrix = data = [
# '.#...',
# '....#',
# '.....',
# '#....',
# '...#.']


# forest_matrix = [
# '#...#',
# '.....',
# '.....',
# '.....',
# '#...#']

# forest_matrix = [
# '#######',
# '#######',
# '#######',
# '#######',
# '#######',
# '#######',
# '#######',
# ]


# forest_matrix = [
# '..#..',
# '.....',
# '#...#',
# '.....',
# '..#..',
# ]

# for x, y_list in enumerate(forest_matrix):
#     print(forest_matrix[x])
#     for y, value in enumerate(y_list):
#         if value == "#":
#             print(x,y)
#             print('top-left')
#             # co-ord from the top left of the square
#             # print(x,y)
#             # now check for the next # at y co-ord
#             print('square-checker')
#             for side_size in range(y+1, len(y_list)):
#                 #gives the side of one size
#                 rotation_possibilities = side_size - y - 1
#                 print("r_pos",rotation_possibilities,x,y)
#                 for rotation in range(0, rotation_possibilities):
#                     if x+rotation < len(forest_matrix):
#                         print(x+rotation, side_size)
#                         if forest_matrix[x+rotation][side_size] == '#':
#                             print('top-right')
#                             print(f'total_rotation = {rotation}')
#                             # print(x,y,side_size)
#                             side = side_size-y
#                             if x+side <= len(forest_matrix):
#                                 print(x+side, side_size-rotation)
#                                 if forest_matrix[x+side][side_size-rotation] == '#':
#                                     print('bottom-right')
#                                     print(x+side-rotation, side_size-side)
#                                     if forest_matrix[x+side-rotation][side_size-side] == '#':
#                                         print('bottom-left')
#                                         total_squares+=1
#             print('square-chcker-end')      

# for x, y_list in enumerate(forest_matrix):
#     for y, value in enumerate(y_list):
#         if value == "#":
#             # print('tree',x,y)
#             for side_size in range(y, len(y_list)):
#                 if side_size == y:
#                     continue
#                 # rotation_possibility = side_size - y
#                 rotation_possibility = 141
#                 for rotation in range(0, rotation_possibility):
#                     # print('rotation: ',rotation)
#                     if x+rotation < len(forest_matrix):
#                         # print(x+rotation, side_size)
#                         if forest_matrix[x+rotation][side_size] == '#':
#                             # print("tree",x+rotation,side_size)
#                             side = side_size-y
#                             if x+side < len(forest_matrix) and side_size-rotation >= 0:
#                                 # print('third_tree',x,side_size,x+side_size,side_size-rotation)
#                                 # print('next-rotation: ',x+side+rotation, side_size-rotation)
#                                 if side_size-rotation < len(forest_matrix) and x+side+rotation < len(forest_matrix):
#                                     if forest_matrix[x+side+rotation][side_size-rotation] == '#':
#                                         # print('third_tree: ',x+side+rotation, side_size-rotation)
#                                         # if x+side-rotation <= 0 and side_size-side >=0:
#                                         # print('fourth-tree',x,side_size,x+side-rotation, side_size-side)
#                                         if forest_matrix[x+side][side_size-side-rotation] == '#':
#                                             total_squares+=1

# forest_matrix = data = [
# '.#...',
# '....#',
# '.....',
# '#....',
# '...#.']

def find_midpoint(x1,y1,x2,y2):
    xc = (x1+x2)/2
    yc = (y1+y2)/2
    return xc,yc

def find_half_diagonal(x1,y1,x2,y2):
    xd = (x1 - x2)/2
    yd = (y1 - y2)/2
    return xd, yd

def get_third_fourth_corner(xc,xd,yc,yd):
    x3 = xc - yd
    y3 = yc + xd
    x4 = xc + yd
    y4 = yc - xd
    return x3, y3, x4, y4

# x1, y1 = 0,1
# x2,y2 = 4,3
# xc , yc = find_midpoint(x1,y1,x2,y2)
# xd, yd = find_half_diagonal(x1,x2,y1,y2)
# x3,y3,x4,y4 = get_third_fourth_corner(xc,xd,yc,yd)
# print("new_coords")
# print(x1,y1,x2,y2,x3,y3,x4,y4)

# total_squares = 0

# total_count = 0

# def find_squares(forest_matrix):
#     global total_squares
#     for x, y_list in enumerate(forest_matrix):
#         for y, value in enumerate(y_list):
#             if value == "#":
#                 print(f"first-tree found at {x,y}")
#                 for square_x in range(x, len(forest_matrix)):
#                     side_size = None
#                     if square_x == x:
#                         for side_size in range(y, len(y_list)):
#                             if side_size == y:
#                                 continue
#                             if forest_matrix[square_x][side_size] == "#":
#                                 print('second-tree at: ',square_x, side_size)
#                                 xc , yc = find_midpoint(x,y,square_x,side_size)
#                                 xd, yd = find_half_diagonal(x,y,square_x,side_size)
#                                 x3,y3,x4,y4 = get_third_fourth_corner(xc,xd,yc,yd)
#                                 x3 = round(x3) 
#                                 y3 = round(y3)
#                                 x4 = round(x4)
#                                 y4 = round(y4)
#                                 # print(x3,y3,x4,y4)
#                                 try:
#                                     if forest_matrix[x3][y3] == '#' and forest_matrix[x4][y4] == '#':
#                                         total_squares += 1
#                                         print('third and fourth tree at',x3,y3 ,' and ',x4,y4)
#                                 except:
#                                     print('no-tree')
#                     else:
#                         for side_size in range(0, len(y_list)):
#                             if forest_matrix[square_x][side_size] == "#":
#                                 print('second-tree at: ',square_x, side_size)
#                                 xc , yc = find_midpoint(x,y,square_x,side_size)
#                                 xd, yd = find_half_diagonal(x,y,square_x,side_size)
#                                 x3,y3,x4,y4 = get_third_fourth_corner(xc,xd,yc,yd)
#                                 x3 = round(x3) 
#                                 y3 = round(y3)
#                                 x4 = round(x4)
#                                 y4 = round(y4)
#                                 # print(x3,y3,x4,y4)
#                                 try:
#                                     if forest_matrix[x3][y3] == '#' and forest_matrix[x4][y4] == '#':
#                                         total_squares += 1
#                                         print('third and fourth tree at',x3,y3 ,' and ',x4,y4)
#                                 except:
#                                     print('no-tree')



def find_squares(forest_matrix):
    global total_squares
    total_squares = 0
    # prevent double counting
    found_squares = set()

    for x, y_list in enumerate(forest_matrix):
        for y, value in enumerate(y_list):
            if value == "#":
                # print(f"first-tree found at {x,y}")
                for square_x in range(x, len(forest_matrix)):
                    side_size = None
                    if square_x == x:
                        for side_size in range(y, len(y_list)):
                            if side_size == y:
                                continue
                            if forest_matrix[square_x][side_size] == "#":
                                # print('second-tree at: ',square_x, side_size)
                                xc , yc = find_midpoint(x,y,square_x,side_size)
                                xd, yd = find_half_diagonal(x,y,square_x,side_size)
                                x3,y3,x4,y4 = get_third_fourth_corner(xc,xd,yc,yd)
                                # print(x3,y3,x4,y4)
                                if int(x3) != x3 or int(y3) != y3 or int(x4) != x4 or int(y4) != y4:
                                    continue
                                x3 = int(x3)
                                y3 = int(y3)
                                x4 = int(x4)
                                y4 = int(y4)
                                if 0 <= x3 < len(forest_matrix) and 0 <= x4 < len(forest_matrix) and 0 <= y3 < len(forest_matrix[x3]) and 0 <= y4 < len(forest_matrix[x4]):
                                    if forest_matrix[x3][y3] == '#' and forest_matrix[x4][y4] == '#':
                                        square = tuple(sorted([(x,y), (square_x,side_size), (x3,y3), (x4,y4)]))
                                        if square not in found_squares:
                                            found_squares.add(square)
                                            total_squares += 1
                                            # print('third and fourth tree at',x3,y3 ,' and ',x4,y4)
                    else:
                        for side_size in range(0, len(forest_matrix[square_x])):
                            if forest_matrix[square_x][side_size] == "#":
                                # print('second-tree at: ',square_x, side_size)
                                xc , yc = find_midpoint(x,y,square_x,side_size)
                                xd, yd = find_half_diagonal(x,y,square_x,side_size)
                                x3,y3,x4,y4 = get_third_fourth_corner(xc,xd,yc,yd)
                                # print(x3,y3,x4,y4)
                                if int(x3) != x3 or int(y3) != y3 or int(x4) != x4 or int(y4) != y4:
                                    continue
                                x3 = int(x3)
                                y3 = int(y3)
                                x4 = int(x4)
                                y4 = int(y4)
                                # check if co-ords inside the matrix
                                if 0 <= x3 < len(forest_matrix) and 0 <= x4 < len(forest_matrix) and 0 <= y3 < len(forest_matrix[x3]) and 0 <= y4 < len(forest_matrix[x4]):
                                    if forest_matrix[x3][y3] == '#' and forest_matrix[x4][y4] == '#':
                                        square = tuple(sorted([(x,y), (square_x,side_size), (x3,y3), (x4,y4)]))
                                        if square not in found_squares:
                                            found_squares.add(square)
                                            total_squares += 1
                                            # print('third and fourth tree at',x3,y3 ,' and ',x4,y4)

    return total_squares


find_squares(forest_matrix)

end = perf_counter()

print(f"Total time: {end - start}")

# print(total_squares)




# def length_of_side(x1,y1,x2,y2):
#     length = math.sqrt(((y2-y1) * (y2-y1)) + ((x2-x1) * (x2-x1) ))
#     return length

# def length_of_diagonal(length):
#     return math.sqrt(length*length + length*length)

# def ratio_diagonal_to_side(diang_length, length):
#     return diang_length / length

# def find_new_vertex(xc,yc, ratio, x2,y2):
#     newx = xc + ratio * (x2 - xc)
#     newy = yc + ratio * (y2 - yc)
#     return newx, newy




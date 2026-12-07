import math
import matplotlib.pyplot as plt


data = [
'#...#',
'.....',
'.....',
'.....',
'#...#']

print(data[0])

x0, y0 = 0,0
x1,y1 = 0,4
x2,y2 = 4,0
x3,y3 = 4,4

angle_30 = 30
angle_45 = 45
angle_60 = 60
# we need theta in radians
def rotate_point(theta, x0, y0, x1,y1):
    rotated_x = x0 + (x1 - x0) * math.cos(theta) - (y1 - y0) * math.sin(theta)
    rotated_y = y0 + (x1 - x0) * math.sin(theta) + (y1 - y0) * math.cos(theta)
    return rotated_x, rotated_y

def rotate_point_2(theta, x1, y1):
    # we assumex and y to be 0
    # convert theta to radian
    radian_theta = theta * (math.pi / 180)
    rotated_x = x1 * math.cos(radian_theta) + y1 * math.sin(radian_theta)
    rotated_y = -x1 * math.sin(radian_theta) + y1 * math.cos(radian_theta)
    return [rotated_x, rotated_y]

# print(rotate_point(angle_30, x0,y0, x1,y1))
# print(rotate_point(angle_45, x0,y0, x1,y1))
# print(rotate_point(angle_60, x0,y0, x1,y1))

"""
.#...
....#
.....
#....
...#.
"""
# print(rotate_point(angle_30, 0,0,0,4))
print(rotate_point_2(angle_30,1,5))
plt.plot([0,0],[0,4],[4,4],[4,0],rotate_point_2(angle_30,0,4),rotate_point_2(angle_30,0,4),rotate_point_2(angle_30,0,4),rotate_point_2(angle_30,0,4))
plt.show()

"""
..#..
.....
#...#
.....
..#..
"""
# print(rotate_point(angle_45,0,0+2,0,4+2))
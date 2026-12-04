import linecache
from aocd import get_data
from dotenv import load_dotenv

load_dotenv()

robot_path = list(get_data(day=2,year=2026))

# we create a circular linked list to represent the path the robot takes

class node():
    element: None | str = None
    next_element: None | node = None

class circular_linked_list():
    head_node: node | None = None
    current_element: None | node = None
    next_element: None | node = None
    total_elements = 0
    def __init__(self, value: str):
        node_object = node()
        node_object.element = value
        self.head_node = node_object
        self.current_element = node_object
        self.next_element = self.head_node
        self.total_elements += 1
        self.head_node.next_element = node_object

    def add_element(self, value: str):
        node_object = node()
        node_object.element = value
        node_object.next_element = self.head_node
        self.current_element.next_element = node_object
        self.current_element = node_object
        self.total_elements += 1

    def move_next(self):
        # assuming we set the linked list to head node first
        start_node = self.current_element
        # current_value = start_node.element
        self.current_element = start_node.next_element
        # return current_value

    def print_all(self):
        start_node = self.head_node
        for i in range(0, self.total_elements):
            print(start_node.element)
            start_node = start_node.next_element

# since the waypoint patterns are in the form of roygbv

way_point = list("roygbv")

ll = circular_linked_list('r')
for waypoints in range(0, len(way_point)):
    if waypoints != 0:
        ll.add_element(way_point[waypoints]) 
# ll.print_all()

# setting current element to head node, because we start from r
ll.current_element = ll.head_node


example_path = list("obbvb")

def path_counter(given_path):
    total_movement = 0
    for move_to in range(0, len(given_path)):
    # for move_to in range(0,len(example_path)):
        # next_waypoint= example_path[move_to]
        next_waypoint= given_path[move_to]
        # print(f"move_to:{next_waypoint}")
        current_movement = 0
        if next_waypoint == ll.current_element.element:
            current_movement += 6
            total_movement += current_movement
            # print("moved full")
            continue
        while True:
            if ll.current_element.element != next_waypoint:
                ll.move_next()
                current_movement += 1
            else:
                # print("total_moved: ",current_movement)
                break
        total_movement += current_movement

    print(total_movement)

# to rearrange the program in a way to the robot travels the maxmimum distance
# current pattern of movement is in a loop of roygbv
# so we need sort the list, then take the element 1 which is the fartest from r
# which would be r, so +6, once all r's are calculated, we go to v,
# then o, then b, then y, then g

path_counter(robot_path)

# robot_path = list("roygbvroygbvroygbv")
# robot_path = list("rybryb")
# robot_path = list("rvvvbg")
# robot_path = list("groovyyoyo")
# robot_path = list("vrvbvg")

# r_count = robot_path.count('r')
# o_count = robot_path.count('o')
# y_count = robot_path.count('y')
# g_count = robot_path.count('g')
# b_count = robot_path.count('b')
# v_count = robot_path.count('v')
# 5 , 4, 1
total_movement_maximum_distance = []
# for max distance, new pathway should be like rvobyg
for i in 'rvbgyo':
    for j in range(0, robot_path.count(i)):
        total_movement_maximum_distance.append(i)

print(total_movement_maximum_distance)
# reset path to headnode
ll.current_element = ll.head_node
path_counter(total_movement_maximum_distance)

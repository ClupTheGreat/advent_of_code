from collections import deque
from aocd import get_data
from dotenv import load_dotenv

load_dotenv()

data = get_data(day=1, year=2026)

id_counter = {}
for i in (data.split()):
    i = int(i)
    if i in id_counter.keys():
        id_counter[i] = id_counter[i] + 1
    else:
        id_counter[i] = 1

kv_tuple_list = []

for key, value in id_counter.items():
    kv_tuple_list.append((value, key))

sorted_tuple = sorted(kv_tuple_list)
print(sorted_tuple)
print(sorted_tuple[-1][1], sorted_tuple[-2][1], sorted_tuple[-3][1])
print(f"Product: {sorted_tuple[-1][1]* sorted_tuple[-2][1]* sorted_tuple[-3][1]}")

# claude output

# from collections import Counter
# from math import prod

# counts = Counter(int(x) for x in data.split())
# top3 = [num for num, _ in counts.most_common(3)]
# print("Three most common:", top3)
# print("Product:", prod(top3))
# 281965740

# print("Three most common: ", top_3_stack)
# print(f"multiple of 3 most common = ", top_3_stack[0] * top_3_stack[1] * top_3_stack[2] )

# wtf, why did wasn't my correct answer accepted before

# part 2

# just resuing the old sorted tuple
print(sorted_tuple[0][1], sorted_tuple[1][1], sorted_tuple[2][1])
print(f"Product: {sorted_tuple[0][1]* sorted_tuple[1][1]* sorted_tuple[2][1]}")
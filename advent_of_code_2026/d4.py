from fontTools.varLib.mutator import curr
from dotenv import load_dotenv
from aocd import get_data

load_dotenv()
data = get_data(day=4,year=2026)

printer_instructions = data.split('\n')

class node:
    value: node | None = None
    next: node | None = None

class circular_ll:
    head_node: node | None = None
    element: node | None = None
    total_elements = 0

    def add(self, value):
        input_node = node()
        input_node.value = value
        input_node.next = self.head_node
        if self.head_node == None:
            self.element = input_node
            self.head_node = self.element
            self.element.next = self.head_node
            self.total_elements+=1
        else:
            self.element.next = input_node
            self.element = self.element.next
            self.total_elements+=1

    def print_all(self):
        print_node = self.head_node
        for i in range(0, self.total_elements):
            print(print_node.value)
            print_node = print_node.next

    def get_all_patterns(self):
        patterns_list = []
        sequential_node = self.head_node
        for i in range(self.total_elements):
            sequence = ""
            iterator_node = sequential_node
            for j in range(self.total_elements):
                if iterator_node.value != '?':
                    sequence = sequence + str(iterator_node.value)
                iterator_node = iterator_node.next
            if sequence not in patterns_list and sequence != "":
                patterns_list.append(sequence) 
            sequential_node = sequential_node.next
        return patterns_list

def get_pattern(instruction: str):
    print(str)
    pass

printer = circular_ll()

# example_string = "rgbrgbrgbr"
example_string = "o??v???y"

for element in example_string:
    printer.add(element)


# printer.add(value='r')
# printer.add(value='g')
# printer.add(value='b')

printer.print_all()
print('---')
patterns = printer.get_all_patterns()

def match_patterns(patterns_list, sequence, max_instructions_required):
    sequence_empty_mask = [1 if x == "?" else 0 for x in sequence]
    for pattern_val in patterns_list:
        pattern = pattern_val
        sequence_length = len(sequence)
        print(f'sequencelen: {sequence_length}')
        if len(pattern) < sequence_length and len(pattern)%len(sequence) == 0:
            pattern *= (len(sequence) // len(pattern))
        else:
            for extend in range(0, len(sequence)):
                if len(pattern) != len(sequence):
                    pattern += pattern[extend]
        current_pattern_mask = [1 if pattern[iterator] != sequence[iterator] else 0 for iterator in range(0,len(pattern))]
        print(current_pattern_mask)
        print(sequence_empty_mask)
        print(pattern)
        print(pattern_val)
            
print('===')

def get_max_sequence_required(sequence):
    first_letter = None 
    last_letter = None
    max_elements_required = 0
    for i in range(0,len(sequence)):
        if first_letter == None:
            if sequence[i] != '?':
                first_letter = sequence[i]
                max_elements_required += 1
                continue
        else:
            if sequence[i] != '?':
                last_letter = sequence[i]
                max_elements_required += 1
    if last_letter == None:
        return 1
    else:
        return max_elements_required

#example 1
# example_string = "rgbrgbrgbr"
# example_string = "?rv"

max_instructions_required = get_max_sequence_required(example_string)
print("max_ins",max_instructions_required) 
match_patterns(patterns, example_string,max_instructions_required = 0)
print('===')

# print(patterns)
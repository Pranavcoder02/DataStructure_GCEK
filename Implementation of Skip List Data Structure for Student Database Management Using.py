
import random

# Create a node
class Node:
    def __init__(self, data, level):
        self.data = data
        self.forward = [None] * (level + 1)


# Create Skip List
class SkipList:
    def __init__(self, max_level):
        self.max_level = max_level
        self.head = Node(-1, max_level)
        self.level = 0

    # Generate random level
    def random_level(self):
        level = 0
        while random.random() < 0.5 and level < self.max_level:
            level += 1
        return level

    # INSERT operation
    def insert(self, data):
        update = [None] * (self.max_level + 1)
        current = self.head

        for i in range(self.level, -1, -1):
            while current.forward[i] and current.forward[i].data < data:
                current = current.forward[i]
            update[i] = current

        current = current.forward[0]

        if current is None or current.data != data:
            new_level = self.random_level()

            if new_level > self.level:
                for i in range(self.level + 1, new_level + 1):
                    update[i] = self.head
                self.level = new_level

            new_node = Node(data, new_level)

            for i in range(new_level + 1):
                new_node.forward[i] = update[i].forward[i]
                update[i].forward[i] = new_node

    # SEARCH operation
    def search(self, data):
        current = self.head

        for i in range(self.level, -1, -1):
            while current.forward[i] and current.forward[i].data < data:
                current = current.forward[i]

        current = current.forward[0]

        if current and current.data == data:
            print("Element found")
        else:
            print("Element not found")

    # DELETE operation
    def delete(self, data):
        update = [None] * (self.max_level + 1)
        current = self.head

        for i in range(self.level, -1, -1):
            while current.forward[i] and current.forward[i].data < data:
                current = current.forward[i]
            update[i] = current

        current = current.forward[0]

        if current and current.data == data:
            for i in range(self.level + 1):
                if update[i].forward[i] == current:
                    update[i].forward[i] = current.forward[i]

            while self.level > 0 and self.head.forward[self.level] is None:
                self.level -= 1

            print("Element deleted")
        else:
            print("Element not found")

    # DISPLAY operation
    def display(self):
        for i in range(self.level, -1, -1):
            current = self.head.forward[i]
            print("Level", i, end=": ")

            while current:
                print(current.data, end=" -> ")
                current = current.forward[i]

            print("None")


# Main program
sl = SkipList(3)

sl.insert(10)
sl.insert(20)
sl.insert(30)
sl.insert(40)

print("Skip List:")
sl.display()

sl.search(20)

sl.delete(30)

print("After deletion:")
sl.display()

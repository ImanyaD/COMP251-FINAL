
class MinHeap:
    def __init__(self):
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left_child(self, i):
        return 2 * i + 1

    def right_child(self, i):
        return 2 * i + 2

    def swap(self, i, j):
        temp = self.heap[i]
        self.heap[i] = self.heap[j]
        self.heap[j] = temp

    def is_empty(self):
        return len(self.heap) == 0

    def insert(self, item):
        self.heap.append(item)
        self.bubble_up(len(self.heap) - 1)

    def bubble_up(self, index):
        while index > 0:
            parent_index = self.parent(index)

            if self.heap[index][0] < self.heap[parent_index][0]:
                self.swap(index, parent_index)
                index = parent_index
            else:
                break

    def extract_min(self):
        if self.is_empty():
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.sift_down(0)

        return root

    def sift_down(self, index):
        size = len(self.heap)

        while True:
            left = self.left_child(index)
            right = self.right_child(index)
            smallest = index

            if left < size and self.heap[left][0] < self.heap[smallest][0]:
                smallest = left

            if right < size and self.heap[right][0] < self.heap[smallest][0]:
                smallest = right

            if smallest != index:
                self.swap(index, smallest)
                index = smallest
            else:
                break

    def display(self):
        print(self.heap)        

class MaxHeap:
    def __init__(self):
        self.heap = []

    def parent(self, i):
        return (i - 1) // 2

    def left_child(self, i):
        return 2 * i + 1

    def right_child(self, i):
        return 2 * i + 2

    def swap(self, i, j):
        temp = self.heap[i]
        self.heap[i] = self.heap[j]
        self.heap[j] = temp

    def is_empty(self):
        return len(self.heap) == 0

    def insert(self, item):
        self.heap.append(item)
        self.bubble_up(len(self.heap) - 1)

    def bubble_up(self, index):
        while index > 0:
            parent_index = self.parent(index)

            if self.heap[index][1] > self.heap[parent_index][1]:
                self.swap(index, parent_index)
                index = parent_index
            else:
                break

    def extract_max(self):
        if self.is_empty():
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self.sift_down(0)

        return root

    def sift_down(self, index):
        size = len(self.heap)

        while True:
            left = self.left_child(index)
            right = self.right_child(index)
            largest = index

            if left < size and self.heap[left][1] > self.heap[largest][1]:
                largest = left

            if right < size and self.heap[right][1] > self.heap[largest][1]:
                largest = right

            if largest != index:
                self.swap(index, largest)
                index = largest
            else:
                break

    def peek(self):
        if self.is_empty():
            return None
        return self.heap[0]

    def display(self):
        print(self.heap)
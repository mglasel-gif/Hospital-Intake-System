class Patient:
    def __init__(self, name, urgency):
        self.name = name
        self.urgency = urgency

    def __repr__(self):
        return f"{self.name}, ({self.urgency})"
    
class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, patient):
        self.heap.append(patient)
        self._bubble_up(len(self.heap) - 1)

    def _bubble_up(self, index):
        while index > 0:
            parent_index = (index - 1) // 2
            if self.heap[index].urgency < self.heap[parent_index].urgency:
                self.heap[index], self.heap[parent_index] = self.heap[parent_index], self.heap[index]
                index = parent_index
            else:
                break

    def extract_min(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        min_patient = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._bubble_down(0)
        return min_patient

    def _bubble_down(self, index):
        while index < len(self.heap):
            left_child = 2 * index + 1
            right_child = 2 * index + 2
            smallest = index
            if left_child < len(self.heap) and self.heap[left_child].urgency < self.heap[smallest].urgency:
                smallest = left_child
            if right_child < len(self.heap) and self.heap[right_child].urgency < self.heap[smallest].urgency:
                smallest = right_child
            if smallest != index:
                self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
                index = smallest
            else:
                break

    def peek(self):
        if not self.heap:
            return None
        return self.heap[0]

    def print_heap(self):
        print("Current Queue:")
        if not self.heap:
            print("- Empty queue -")
        for patient in self.heap:
            print(f"- {patient.name} ({patient.urgency})")

# Test your MinHeap class here including edge cases

if __name__ == "__main__":
    heap = MinHeap()
    heap.insert(Patient("Jordan", 3))
    heap.insert(Patient("Taylor", 1))
    heap.insert(Patient("Avery", 5))
    heap.print_heap()

    next_up = heap.peek()
    if next_up:
        print(f"\nNext up: {next_up.name}, {next_up.urgency}")

    served = heap.extract_min()
    if served:
        print(f"\nServed: {served.name}")
        heap.print_heap()
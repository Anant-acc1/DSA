class TaskManager:
    def __init__(self):
        self.heap = []

    def _down_heap(self, index):
        lc, rc = 2 * index + 1, 2 * index + 2
        min_c_index = index
        if lc < len(self.heap) and self.heap[lc][0] < self.heap[min_c_index][0]:
            min_c_index = lc
        if rc < len(self.heap) and self.heap[rc][0] < self.heap[min_c_index][0]:
            min_c_index = rc
        if min_c_index != index:
            self.heap[index], self.heap[min_c_index] = self.heap[min_c_index], self.heap[index]
            self._down_heap(min_c_index)
        return

    def _up_heap(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.heap[index][0] < self.heap[parent][0]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            self._up_heap(parent)
        return

    def add_task(self, priority, description):
        """
        Insert a new task maintaining min-heap property
        """
        self.heap.append((priority, description))
        if len(self.heap) > 1:
            self._up_heap(len(self.heap) - 1)
        return

    def execute_task(self):
        """
        Remove and return the task with the highest priority
        """
        if not self.heap:
            return None
        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
        removed = self.heap.pop(-1)
        self._down_heap(0)
        return removed

    def peek_next_task(self):
        """
        Return the task with the highest priority without removing it
        """
        if self.heap:
            return self.heap[0]
        return None

    def show_tasks(self):
        """
        Print the tasks in the heap
        """
        for task in self.heap:
            print(task)
        return

    def change_priority(self, description, new_priority):
        """
        Find a task by description and change its priority
        """
        for i in range(len(self.heap)):
            if self.heap[i][1] == description:
                self.heap.pop(i)
                self.add_task(new_priority, description)
                return

    def get_task_count(self):
        """
        Return the number of tasks in the system
        """
        return len(self.heap)


def test_task_manager():
    tm = TaskManager()
    tm.add_task(3, "Complete assignment")
    tm.add_task(1, "Fix server bug")
    tm.add_task(2, "Prepare presentation")
    print("All Tasks:")
    tm.show_tasks()
    print("\nNext Task:")
    print(tm.peek_next_task())
    print("\nExecuting Task:")
    print(tm.execute_task())
    tm.show_tasks()
    print("\nChanging priority of 'Complete assignment' to 0...")
    tm.change_priority("Complete assignment", 0)
    tm.show_tasks()
    print("\nTotal tasks in system:", tm.get_task_count())


test_task_manager()
class EventLogger:
    def __init__(self):
        self.heap = []

    def _upheap(self, index):
        parent = (index - 1) // 2
        while index > 0 and self.heap[index][0] > self.heap[parent][0]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            self._upheap(parent)
        return

    def _down_heap(self, index):
        lc, rc = 2 * index + 1, 2 * index + 2
        max_c_index = index
        if lc < len(self.heap) and self.heap[lc][0] > self.heap[max_c_index][0]:
            max_c_index = lc
        if rc < len(self.heap) and self.heap[rc][0] > self.heap[max_c_index][0]:
            max_c_index = rc
        if max_c_index != index:
            self.heap[index], self.heap[max_c_index] = self.heap[max_c_index], self.heap[index]
            self._down_heap(max_c_index)

    def log_event(self, severity, description):
        """
        Insert a new event maintaining max-heap property
        """
        self.heap.append((severity, description))
        if len(self.heap) > 1:
            self._upheap(len(self.heap) - 1)
        return

    def get_most_severe(self):
        """
        Remove and return the event with the highest severity
        """
        if not self.heap:
            return None
        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
        removed = self.heap.pop()
        self._down_heap(0)
        return removed

    def peek_most_severe(self):
        """
        Return the most severe event without removing it
        """
        if self.heap:
            return self.heap[0]
        return None

    def show_events(self):
        """
        Print the events in the heap
        """
        for task in self.heap:
            print(task)
        return

    def update_severity(self, description, new_severity):
        """
        Find an event by description and change its severity
        """
        for i in range(len(self.heap)):
            if self.heap[i][1] == description:
                self.heap.pop(i)
                self.log_event(new_severity, description)
                return

    def get_event_count(self):
        """
        Return the number of events in the system
        """
        return len(self.heap)


def test_event_logger():
    logger = EventLogger()
    logger.log_event(5, "Low disk space warning")
    logger.log_event(10, "System crash detected")
    logger.log_event(7, "High memory usage")
    print("All Events:")
    logger.show_events()
    print("\nMost Severe Event:")
    print(logger.peek_most_severe())
    print("\nHandling Most Severe Event:")
    print(logger.get_most_severe())
    logger.show_events()
    print("\nUpdating severity of 'Low disk space warning' to 12...")
    logger.update_severity("Low disk space warning", 12)
    logger.show_events()
    print("\nTotal events in system:", logger.get_event_count())


test_event_logger()
import random

class Contestant:
    def __init__(self, name , chest_number , country , time=0):
        """
        Initialize the contestant with the following attributes:
        name : The contestant’s name.
        chest_number : The contestant’s chest number.
        country : The country the contestant represents.
        time : The time taken by the contestant in the heat (default is 0).
        """
        self.name = name
        self.chest_number = chest_number
        self.country = country
        self.time = time

    def __str__(self):
        """
        Return a formatted string representing the contestant.
        """
        return f"Name: {self.name}, chest number: {self.chest_number}, country: {self.country}, time: {self.time}"

class Node:
    """
    Initialize the node with a contestant object.
    contestant : Contestant object to store in the node.
    prev : A reference to the previous node (initialized to None).
    next : A reference to the next node (initialized to None).
    """
    def __init__(self, contestant):
        self.contestant = contestant
        self.prev = None
        self.next = None

class LinkedList:
    def __init__(self):
        """
        Initialize an empty linked list.
        head : Points to the first node in the list.
        tail : Points to the last node in the list.
        """
        self.head = None
        self.tail = None

    def append(self, contestant):
        """
        Add a new contestant to the end of the linked list.
        contestant : The contestant object to add to the list.
        If the list is empty, set both head and tail to the new node.
        Otherwise, add the new node to the end of the list.
        """
        new_node = Node(contestant)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

    def sort_by_time(self):
        """
        Sort the linked list based on the time attribute of the contestants.
        If the list is empty, do nothing.
        Otherwise, perform insertion sort on the list.
        """
        if self.head is None or self.head.next is None:
            return

        current = self.head.next
        while current is not None:
            next_node = current.next
            key_contestant = current.contestant

            pos = current.prev
            while pos is not None and pos.contestant.time > key_contestant.time:
                pos.next.contestant = pos.contestant
                pos = pos.prev

            if pos is None:
                self.head.contestant = key_contestant
            else:
                pos.next.contestant = key_contestant

            current = next_node

    def get_top_performers(self, M):
        """
        Retrieve the top M performers from the list.
        M: The number of top performers to retrieve. The function returns a python list of top performers.
        """
        top_performers = []
        current = self.head
        while current is not None and len(top_performers) < M:
            top_performers.append(current.contestant)
            current = current.next
        return top_performers

def simulate_heat(contestants, N, M):
    """
    Simulate heats by dividing contestants into multiple heats, assigning random times,
    and recursively selecting the top performers until only one heat remains.
    :param contestants: Python list of Contestant objects.
    :param N: Number of contestants per heat.
    :param M: Number of top performers to select from each heat.
    """
    for contestant in contestants:
        contestant.time = round(random.uniform(9.0, 12.0), 2)

    if len(contestants) <= N:
        heat = LinkedList()
        for contestant in contestants:
            heat.append(contestant)
        heat.sort_by_time()

        return heat.get_top_performers(3)

    next_round_contestants = []

    for i in range(0, len(contestants), N):
        heat_contestants = contestants[i:i + N]
        heat = LinkedList()
        for contestant in heat_contestants:
            heat.append(contestant)
        heat.sort_by_time()
        next_round_contestants.extend(heat.get_top_performers(min(M, len(heat_contestants))))

    return simulate_heat(next_round_contestants, N, M)

def test():
    contestants = [
        Contestant("Contestant A", 1, "Country A"),
        Contestant("Contestant B", 2, "Country B"),
        Contestant("Contestant C", 3, "Country C"),
        Contestant("Contestant D", 4, "Country D"),
        Contestant("Contestant E", 5, "Country E"),
        Contestant("Contestant F", 6, "Country F"),
        Contestant("Contestant G", 7, "Country G"),
        Contestant("Contestant H", 8, "Country H")
    ]

    N = 4 #Number of contestants per heat
    M = 2 #Number of top performers to select from each heat

    winners = simulate_heat(contestants, N, M)
    print("Final winners:")
    Medals = ["Gold", "Silver", "Bronze"]
    for i, winner in enumerate(winners):
        print(f"{Medals[i]}: {winner}")

test()
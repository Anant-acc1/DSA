class Student:
    def __init__(self, id, name, cgpa, degree, year, sem, courses) -> None:
        self.id = id
        self.name = name
        self.cgpa = cgpa
        self.degree = degree
        self.year = year
        self.sem = sem
        self.subjects = courses
        self.height = 1
        self.left = None
        self.right = None
        self.parent = None


class Student_Management_System:
    def __init__(self) -> None:
        self.root = None

    def height(self, node):
        if not node:
            return 0
        return max(self.height(node.left), self.height(node.right)) + 1

    def balance(self, node):
        if not node:
            return 0
        return self.height(node.left) - self.height(node.right)

    def right_rotate(self, node):
        new_root = node.left
        new_root.parent = node.parent
        node.left = new_root.right
        if new_root.right:
            new_root.right.parent = node
        new_root.right = node
        node.parent = new_root
        if new_root.parent:
            if new_root.parent.left == node:
                new_root.parent.left = new_root
            else:
                new_root.parent.right = new_root
        else:
            self.root = new_root
        return new_root

    def left_rotate(self, node):
        new_root = node.right
        new_root.parent = node.parent
        node.right = new_root.left
        if new_root.left:
            new_root.left.parent = node
        new_root.left = node
        node.parent = new_root
        if new_root.parent:
            if new_root.parent.left == node:
                new_root.parent.left = new_root
            else:
                new_root.parent.right = new_root
        else:
            self.root = new_root
        return new_root

    def rebalance(self, node):
        while node:
            bal = self.balance(node)

            if bal > 1:
                if self.balance(node.left) < 0:
                    node.left = self.left_rotate(node.left)
                node = self.right_rotate(node)
            elif bal < -1:
                if self.balance(node.right) > 0:
                    node.right = self.right_rotate(node.right)
                node = self.left_rotate(node)
            else:
                node = node.parent

    def search(self, ID):
        cur = self.root
        while cur and cur.id != ID:
            cur = cur.left if cur.id > ID else cur.right
        return cur

    def insert(self, SID, Name, CGPA, Degree, Year, Semester, Subjects):
        new_node = Student(SID, Name, CGPA, Degree, Year, Semester, Subjects)
        if not self.root:
            self.root = new_node
            return
        cur = self.root
        while cur:
            if cur.id > SID:
                if cur.left:
                    cur = cur.left
                else:
                    break
            else:
                if cur.right:
                    cur = cur.right
                else:
                    break
        new_node.parent = cur
        if cur.id > SID:
            cur.left = new_node
        else:
            cur.right = new_node
        self.rebalance(new_node.parent)
        return

    def Update_Student_details(self, SID, subjects=None, cgpa=None, year=None, sem=None):
        found = self.search(SID)
        if found:
            if subjects:
                found.subjects = subjects
            if cgpa:
                found.cgpa = cgpa
            if year:
                found.year = year
            if sem:
                found.sem = sem
        return


if __name__ == "__main__":
    # Create the management system
    sms = Student_Management_System()

    # Insert studentsz
    sms.insert(1, "Alice", 3.5, "BSc", 2, 1, ["Math", "Physics"])
    sms.insert(2, "Bob", 3.8, "BSc", 3, 2, ["Chemistry", "Biology"])

    # Search for a student
    student = sms.search(1)
    print("Found:", student.name if student else "Not found")  # Should print "Found: Alice"

    # Update student details
    sms.Update_Student_details(1, cgpa=3.9, year=3)
    student = sms.search(1)
    print("Updated CGPA:", student.cgpa)  # Should print "Updated CGPA: 3.9"
    print("Updated Year:", student.year)  # Should print "Updated Year: 3"

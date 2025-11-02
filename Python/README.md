# Python Directory

This directory contains sample implementations of the DSA repository in Python.

## Purpose

These directory serve as:
- **Templates** for structuring code in each language
- **Demonstrations** of the documentation standards
- **Reference implementations** showing best practices
- **Testing examples** for the setup workflow

## Structure

```
examples/
├── Python/                 # Python implementation
│   ├── algorithms/
│   │   ├── sorting/
│   │   │   ├── generator.py
│   │   │   ├── Bubble-Sort.py
│   │   │   ├── Heap-Sort.py
│   │   │   ├── Insertion-Sort.py
│   │   │   ├── Merge-Sort.py
│   │   │   ├── Quick-Sort.py
│   │   │   ├── Radix-Sort.py
│   │   │   └── Selection-Sort.py
│   │   └── Graph/
│   │       ├── Converter.py
│   │       ├── Topological-Sort.py
│   │       ├── Un-Weighted/
│   │       │   └── Traversal/
│   │       │       ├── BFS.py
│   │       │       └── DFS.py
│   │       └── Weighted/
│   │           └── Traversal/
│   │               └── Dijkstras.py
│   └── DSA/
│       ├── Hash-Table
│       │   ├── Hash_Constructor.py
│       │   └── Images # Load density of the table for different hash function
│       ├── 2,4-Trees.py
│       ├── AVL.py
│       ├── BST.py
│       ├── Circular-queue.py
│       ├── Linked-list.py
│       ├── Queue.py
│       └── Stack.py
└── README.md               # This file
```

## Running the Examples

### Python Example
```bash
cd Python/Code
python3 algorithms/sorting/bubble_sort.py
```

## Key Features Demonstrated

### Documentation Standards
- **Algorithm description** with complexity analysis
- **Clear function/method documentation** with parameters and return values
- **Inline comments** explaining key logic
- **Time and space complexity** specifications

### Code Structure
- **Modular design** with separate functions for different variants
- **Error handling** for edge cases (empty arrays, single elements)
- **Test cases** included in main execution
- **Consistent naming conventions** for each language

### Best Practices
- **Optimization techniques** (early termination in bubble sort)
- **Multiple test scenarios** including edge cases
- **Performance considerations** documented
- **Language-specific idioms** and conventions

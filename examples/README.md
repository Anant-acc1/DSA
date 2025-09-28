# Examples Directory

This directory contains sample implementations demonstrating how code should be organized in language-specific branches of the DSA repository.

## Purpose

These examples serve as:
- **Templates** for structuring code in each language
- **Demonstrations** of the documentation standards
- **Reference implementations** showing best practices
- **Testing examples** for the setup workflow

## Structure

```
examples/
├── python-example/           # Python implementation example
│   └── algorithms/
│       └── sorting/
│           └── bubble_sort.py
├── cpp-example/             # C++ implementation example  
│   └── algorithms/
│       └── sorting/
│           └── bubble_sort.cpp
└── README.md               # This file
```

## Running the Examples

### Python Example
```bash
cd examples/python-example
python3 algorithms/sorting/bubble_sort.py
```

### C++ Example
```bash
cd examples/cpp-example
g++ -std=c++11 -o bubble_sort algorithms/sorting/bubble_sort.cpp
./bubble_sort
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

## How Language Branches Would Work

In actual language branches, the structure would be:

```
python/                     # Python branch
├── algorithms/
│   └── sorting/
│       ├── bubble_sort.py
│       ├── quick_sort.py
│       └── merge_sort.py
├── data-structures/
│   └── linked-lists/
│       └── singly_linked_list.py
├── tests/
└── README.md

cpp/                        # C++ branch  
├── algorithms/
│   └── sorting/
│       ├── bubble_sort.cpp
│       ├── quick_sort.cpp
│       └── merge_sort.cpp
├── data-structures/
│   └── linked-lists/
│       └── singly_linked_list.cpp
├── tests/
└── README.md
```

## Creating a New Language Branch

To create a new language branch with proper structure:

1. **Switch to main branch:**
   ```bash
   git checkout main
   ```

2. **Create new language branch:**
   ```bash
   git checkout -b <language-name>
   ```

3. **Use the setup script:**
   ```bash
   ./setup_language.sh <language-name>
   ```

4. **Start implementing:**
   - Follow the directory structure from TEMPLATE_STRUCTURE.md
   - Use these examples as reference for documentation style
   - Follow the guidelines in CONTRIBUTING.md

## Note

These examples are kept in the main branch for reference only. In actual practice, each language implementation would exist only in its respective branch to keep the repository clean and focused.
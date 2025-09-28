# Contributing to DSA Repository

Thank you for your interest in contributing to this Data Structures and Algorithms repository!

## Getting Started

### Prerequisites
- Git installed on your machine
- Development environment set up for your preferred language
- Basic knowledge of data structures and algorithms

### Repository Structure

This repository uses a **branch-per-language** approach:
- Each programming language has its own branch (e.g., `python`, `cpp`, `rust`)
- The `main` branch contains general documentation and repository setup
- Language-specific implementations are kept in their respective branches

## How to Contribute

### 1. Choose Your Language Branch

Switch to the appropriate language branch:
```bash
git checkout python  # or cpp, rust, java, javascript, go
```

If the language branch doesn't exist yet, create it:
```bash
git checkout main
git checkout -b <language-name>
```

### 2. Set Up Directory Structure

Follow this standard structure in each language branch:
```
/
├── algorithms/
│   ├── sorting/
│   │   ├── bubble_sort.*
│   │   ├── quick_sort.*
│   │   └── merge_sort.*
│   ├── searching/
│   │   ├── binary_search.*
│   │   └── linear_search.*
│   ├── graph/
│   │   ├── bfs.*
│   │   ├── dfs.*
│   │   └── dijkstra.*
│   └── dynamic-programming/
│       ├── fibonacci.*
│       └── knapsack.*
├── data-structures/
│   ├── arrays/
│   ├── linked-lists/
│   ├── trees/
│   │   ├── binary_tree.*
│   │   └── avl_tree.*
│   ├── graphs/
│   └── hash-tables/
├── tests/
│   └── (test files matching the above structure)
└── README.md (language-specific)
```

### 3. Coding Standards

#### General Guidelines
- **Clear and descriptive naming**: Use meaningful variable and function names
- **Comments**: Add comments explaining the algorithm logic, time/space complexity
- **Documentation**: Include docstrings/comments with:
  - Algorithm description
  - Time complexity: O(?)
  - Space complexity: O(?)
  - Example usage

#### Language-Specific Standards

**Python:**
- Follow PEP 8 style guide
- Use type hints where appropriate
- Include docstrings with complexity analysis

**C++:**
- Follow Google C++ Style Guide
- Use meaningful variable names
- Include header comments with complexity

**Rust:**
- Follow Rust naming conventions
- Use proper error handling
- Include documentation comments (`///`)

**Java:**
- Follow Oracle Java Code Conventions
- Use proper JavaDoc comments
- Implement proper exception handling

**JavaScript:**
- Follow Airbnb JavaScript Style Guide
- Use JSDoc for documentation
- Include example usage

**Go:**
- Follow Go Code Review Comments
- Use proper Go doc comments
- Follow Go naming conventions

### 4. Testing

- Add test cases for your implementations
- Include edge cases and boundary conditions
- Test with various input sizes
- Verify time/space complexity claims when possible

### 5. Commit Guidelines

Use clear, descriptive commit messages:
```bash
git commit -m "Add binary search implementation with tests"
git commit -m "Optimize quick sort with 3-way partitioning"
git commit -m "Fix edge case in AVL tree rotation"
```

### 6. Pull Request Process

1. Create a feature branch from the language branch:
   ```bash
   git checkout python
   git checkout -b python-add-heap-sort
   ```

2. Make your changes and test thoroughly

3. Commit your changes with descriptive messages

4. Push to your feature branch:
   ```bash
   git push origin python-add-heap-sort
   ```

5. Create a Pull Request to merge into the language branch (not main)

6. Include in your PR description:
   - What algorithm/data structure you implemented
   - Time and space complexity
   - Any special considerations or optimizations

## Code Review Criteria

Your contributions will be reviewed for:
- **Correctness**: Algorithm works as expected
- **Efficiency**: Reasonable time/space complexity
- **Code Quality**: Clean, readable, well-documented code
- **Testing**: Adequate test coverage
- **Consistency**: Follows repository structure and conventions

## Questions or Issues?

- Open an issue for bugs or suggestions
- Use discussions for questions about algorithms or implementations
- Tag your issues with appropriate language labels

Thank you for contributing! 🎉
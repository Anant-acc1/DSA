# DSA - Data Structures and Algorithms

Welcome to the DSA repository! This repository contains implementations of various data structures and algorithms in multiple programming languages.

## Repository Structure

This repository uses a **branch-based approach** for organizing code by programming language. Each language has its own dedicated branch to keep implementations clean and language-specific.

### Available Language Branches

- `python` - Python implementations
- `cpp` - C++ implementations  
- `rust` - Rust implementations
- `java` - Java implementations
- `javascript` - JavaScript implementations
- `go` - Go implementations

### Branch Naming Convention

- Language branches: `<language-name>` (e.g., `python`, `cpp`, `rust`)
- Feature branches: `<language>-<feature>` (e.g., `python-sorting`, `cpp-trees`)

## Getting Started

### To work with a specific language:

1. **Switch to the language branch:**
   ```bash
   git checkout python  # or any other language
   ```

2. **Create a new feature branch:**
   ```bash
   git checkout -b python-binary-search
   ```

3. **Work on your implementation and commit:**
   ```bash
   git add .
   git commit -m "Add binary search implementation"
   git push origin python-binary-search
   ```

### To add a new language:

1. Create a new branch from main:
   ```bash
   git checkout main
   git checkout -b <language-name>
   ```

2. Set up the basic directory structure for that language
3. Push the new branch to establish it

## Directory Structure (per language branch)

```
/
├── algorithms/
│   ├── sorting/
│   ├── searching/
│   ├── graph/
│   └── dynamic-programming/
├── data-structures/
│   ├── arrays/
│   ├── linked-lists/
│   ├── trees/
│   ├── graphs/
│   └── hash-tables/
├── tests/
└── README.md (language-specific)
```

## Contributing

1. Choose the appropriate language branch
2. Follow the directory structure conventions
3. Include proper documentation and comments
4. Add test cases when possible
5. Create a pull request to merge into the language branch

## Languages Supported

- **Python** - Focus on readability and algorithmic clarity
- **C++** - Performance-optimized implementations
- **Rust** - Memory-safe systems programming approach
- **Java** - Object-oriented implementations
- **JavaScript** - Web-friendly algorithms
- **Go** - Concurrent and efficient implementations

Happy coding! 🚀

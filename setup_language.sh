#!/bin/bash

# DSA Repository Language Branch Setup Script
# This script helps set up the basic directory structure for a new language branch

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Function to print colored output
print_info() {
    echo -e "${GREEN}[INFO]${NC} $1"
}

print_warning() {
    echo -e "${YELLOW}[WARNING]${NC} $1"
}

print_error() {
    echo -e "${RED}[ERROR]${NC} $1"
}

# Function to create directory structure
create_structure() {
    local language=$1
    
    print_info "Creating directory structure for $language branch..."
    
    # Create algorithm directories
    mkdir -p algorithms/{sorting,searching,graph,dynamic-programming,string,mathematical}
    
    # Create data structure directories
    mkdir -p data-structures/{arrays,linked-lists,stacks,queues,trees,graphs,hash-tables}
    
    # Create test directories
    mkdir -p tests/{test_algorithms,test_data_structures}
    
    # Create utility directory
    mkdir -p utils
    
    print_info "Directory structure created successfully!"
}

# Function to create language-specific README
create_readme() {
    local language=$1
    local language_upper=$(echo "$language" | tr '[:lower:]' '[:upper:]')
    
    cat > README.md << EOF
# DSA - $language_upper Implementations

This branch contains Data Structures and Algorithms implementations in $language_upper.

## Directory Structure

\`\`\`
/
├── algorithms/          # Algorithm implementations
├── data-structures/     # Data structure implementations  
├── tests/              # Test files
└── utils/              # Utility functions
\`\`\`

## Getting Started

### Prerequisites
- TODO: Add $language specific prerequisites

### Running the Code
- TODO: Add instructions for running $language code

### Running Tests
- TODO: Add instructions for running tests

## Implemented Algorithms

### Sorting
- [ ] Bubble Sort
- [ ] Selection Sort
- [ ] Insertion Sort
- [ ] Merge Sort
- [ ] Quick Sort
- [ ] Heap Sort

### Searching
- [ ] Linear Search
- [ ] Binary Search

### Graph Algorithms
- [ ] BFS (Breadth-First Search)
- [ ] DFS (Depth-First Search)
- [ ] Dijkstra's Algorithm

## Implemented Data Structures

### Linear Data Structures
- [ ] Array/Dynamic Array
- [ ] Linked List
- [ ] Stack
- [ ] Queue

### Trees
- [ ] Binary Tree
- [ ] Binary Search Tree
- [ ] AVL Tree

### Graphs
- [ ] Adjacency Matrix
- [ ] Adjacency List

## Contributing

Please refer to the main repository's CONTRIBUTING.md for guidelines.

## Code Style

- TODO: Add $language specific style guidelines
- TODO: Add documentation standards

## Testing

- TODO: Add testing framework information
- TODO: Add coverage requirements
EOF

    print_info "Language-specific README.md created!"
}

# Main script logic
main() {
    if [ $# -ne 1 ]; then
        print_error "Usage: $0 <language-name>"
        print_info "Example: $0 python"
        print_info "Example: $0 cpp"
        exit 1
    fi
    
    local language=$1
    
    # Check if we're in a git repository
    if [ ! -d ".git" ]; then
        print_error "This script must be run from the root of the DSA git repository"
        exit 1
    fi
    
    # Check current branch
    current_branch=$(git rev-parse --abbrev-ref HEAD)
    
    if [ "$current_branch" = "$language" ]; then
        print_info "Already on $language branch. Setting up directory structure..."
        create_structure "$language"
        create_readme "$language"
    else
        print_warning "Current branch is '$current_branch', not '$language'"
        print_info "To create and switch to $language branch, run:"
        echo "  git checkout main"
        echo "  git checkout -b $language"
        echo "  ./setup_language.sh $language"
        exit 1
    fi
    
    print_info "Setup complete for $language branch!"
    print_info "You can now start implementing algorithms and data structures."
    print_warning "Don't forget to:"
    echo "  1. Update the README.md with language-specific details"
    echo "  2. Add your first implementation"
    echo "  3. Create appropriate tests"
    echo "  4. Commit and push your changes"
}

# Run main function with all arguments
main "$@"
# Prompt: Create GitHub Documentation for Today's Python Learning (5 November 2026)

Act as an experienced Python developer and technical documentation writer.

Create detailed, beginner-friendly, GitHub-ready Markdown notes covering everything I learned and practised today.

## Topics to Cover

### 1. Python Mutable and Immutable Objects
- What are mutable and immutable objects?
- Mutable vs immutable data types.
- How Python handles objects in memory.
- Examples using lists, dictionaries, sets, tuples, strings and integers.

### 2. Mutation vs Reassignment
- Difference between mutation and reassignment.
- How `.append()` changes the original list.
- Why reassignment behaves differently.
- Function arguments and object references.
- Practical code examples.

### 3. Shallow Copy vs Deep Copy
- What is copying in Python?
- Difference between assignment, shallow copy and deep copy.
- Different ways to create shallow copies:
  - `copy()`
  - Slicing `[:]`
  - `list()`
  - `copy.copy()`
- How to create deep copies using `copy.deepcopy()`.
- Nested list examples.
- Memory reference diagrams.
- Common mistakes and interview questions.

### 4. Mutable Default Arguments
- What are default arguments?
- Why mutable default arguments can cause unexpected behaviour.
- Why default values are evaluated only once.
- Correct approach using `None`.

### 5. Python LEGB Rule
Explain Python's variable lookup mechanism:
- Local
- Enclosing
- Global
- Built-in

Include practical examples and scope resolution diagrams.

### 6. Global and Nonlocal Keywords
- What is a global variable?
- How the `global` keyword works.
- What is an enclosing scope?
- How the `nonlocal` keyword works.
- Difference between `global` and `nonlocal`.
- Examples and common errors.

### 7. Closures in Python
- What is a closure?
- How nested functions work.
- How inner functions remember variables from enclosing functions.
- Real-world use cases.
- Practical examples.

### 8. Late Binding in Closures
- What is late binding?
- Why closures can return unexpected values inside loops.
- How default arguments solve the late-binding problem.
- Other ways to avoid late binding.
- Detailed code walkthrough.

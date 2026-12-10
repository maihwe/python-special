# Topic 16: Functions - Exercises

## Overview

These exercises teach you to define and use functions for code reusability and organization. You'll progress from simple functions to higher-order functions and complex patterns.

Use the [worked function contracts](01-functions-lecture.md#worked-lesson) for return values, keyword arguments, and recursion. [Examples 5, 7, 12, 14–15, and 19–25](02-functions-examples.py) cover unpacking, defaults, scope, variable arguments, callbacks, and recursion.

---

## Exercise 1: Simple Function Definition

**Write a program that:**
- Defines function that takes one parameter
- Returns calculated value
- Calls function multiple times
- Displays results

**Example:**
```
Function: square(x)
square(5) = 25
square(10) = 100
square(3) = 9
```

**Concepts:** Function definition, parameters, return values

---

## Exercise 2: Multiple Parameters

**Write a program that:**
- Defines function with 3 parameters
- Calculates `price * quantity` and applies `tax_rate` as a decimal fraction
- Calls function with different arguments
- Shows results

**Example:**
```
Function: calculate_total(price, quantity, tax_rate)
calculate_total(10, 5, 0.08) = 54.0
calculate_total(25, 3, 0.04) = 78.0
```

**Concepts:** Multiple parameters, calculations

---

## Exercise 3: Multiple Return Values

**Write a program that:**
- Defines a function that returns minimum, maximum, and average for a nonempty list of numbers
- Unpacks returned values
- Uses returned values in calculations
- Displays all results

**Example:**
```
Function returns: (min, max, average)
Input: [1, 2, 3, 4, 5]
min=1, max=5, average=3.0
```

**Concepts:** Tuple returns, unpacking

---

## Exercise 4: Default Parameters

**Write a program that:**
- Defines function with default parameters
- Calls with and without defaults
- Shows difference in behavior
- Handles various cases

**Example:**
```
greet(name) with default greeting="Hello"
greet("Alice") → Hello, Alice!
greet("Bob", "Hi") → Hi, Bob!
```

**Concepts:** Default parameters, optional arguments

---

## Exercise 5: Scope and Local Variables

**Write a program that:**
- Demonstrates local vs global variables
- Shows variable shadowing
- Explains scope rules
- Modifies and tracks variables

**Example:**
```
Global x = 10
Inside function: x = 20
After function: x = 10 (unchanged)
```

**Concepts:** Local scope, global scope, shadowing

---

## Exercise 6: *args - Variable Arguments

**Write a program that:**
- Defines function using *args
- Accepts any number of arguments
- Processes variable number of inputs
- Shows flexibility

**Example:**
```
sum_all(1, 2, 3) = 6
sum_all(1, 2, 3, 4, 5) = 15
```

**Concepts:** *args, variable arguments, flexibility

---

## Exercise 7: **kwargs - Keyword Arguments

**Write a program that:**
- Defines function using **kwargs
- Accepts keyword arguments
- Processes as dictionary
- Displays key-value pairs

**Example:**
```
print_config(debug=True, host="localhost", port=8000)
debug: True
host: localhost
port: 8000
```

**Concepts:** **kwargs, keyword arguments, dictionaries

---

## Exercise 8: Function Processing Lists

**Write a program that:**
- Defines functions to process lists
- Doubles all values
- Filters the even values from the original list
- Transforms data

**Example:**
```
Original: [1, 2, 3, 4, 5]
Doubled: [2, 4, 6, 8, 10]
Evens: [2, 4]
```

**Concepts:** List processing, filtering, transformations

---

## Exercise 9: Higher-Order Functions

**Write a program that:**
- Defines function that takes function as parameter
- Applies function to items
- Passes a function as the `key` to `sorted()` as in the lecture
- Tries `map()` and `filter()` with functions from the exercise as in Examples 21 and 22. Wrap the results with `list()` to display them.

**Example:**
```
apply(add, 5, 3) = 8
apply(multiply, 5, 3) = 15
list(map(square, [1, 2, 3])) = [1, 4, 9]
list(filter(is_even, [1, 2, 3, 4])) = [2, 4]
```

**Concepts:** Higher-order functions, callbacks, functional programming

---

## Exercise 10: Recursion

**Write a program that:**
- Defines recursive function
- Handles base case and recursive case
- Calculates factorial for nonnegative integers, returning `1` for `0` and raising `ValueError` for negative input
- Shows the chain of recursive calls for a small input as in the lecture

**Example:**
```
factorial(5) = 120
factorial(0) = 1
```

**Concepts:** Recursion, base case, recursive case

For another practice problem, use base values `0` and `1` for `fibonacci(0)` and `fibonacci(1)`, then add the preceding two terms for later positions. Expect `fibonacci(6) == 8`.

---

## Challenge Exercises (Optional)

### Challenge 1: Data Processing Pipeline
- Create functions to:
  - Load data (from list)
  - Clean data (remove invalid)
  - Transform data (apply operations)
  - Analyze data (calculate statistics)
- Chain functions together
- Show input and output at each stage

### Challenge 2: Calculator with Functions
- Create functions for:
  - Each operation (add, subtract, multiply, divide)
  - Memory storage
  - Command parsing
- Build interactive calculator
- Handle edge cases (division by zero, etc.)

### Challenge 3: Game Logic Functions
- Create functions for:
  - Player movement
  - Collision detection
  - Score calculation
  - Win/lose conditions
- Simulate game loop
- Track game state

### Challenge 4: Text Processing Suite
- Create functions for:
  - Word frequency analysis
  - Text statistics (length, unique words)
  - Text transformation (uppercase, reverse)
  - Pattern matching
- Combine functions into pipeline
- Generate text report

---

## Tips for Success

1. **Single responsibility:** Each function does one thing
2. **Clear names:** Name clearly shows what function does
3. **Docstrings:** Document what function does
4. **Handle edge cases:** Empty lists, None values, etc.
5. **Return vs print:** Return for reusability, print for output

---

## Key Takeaways

After these exercises, you should:
- ✅ Define functions with parameters
- ✅ Return single and multiple values
- ✅ Use default and optional parameters
- ✅ Understand scope and local variables
- ✅ Use *args and **kwargs
- ✅ Process lists with functions
- ✅ Create higher-order functions
- ✅ Write recursive functions
- ✅ Compose functions together
- ✅ Organize code into reusable functions


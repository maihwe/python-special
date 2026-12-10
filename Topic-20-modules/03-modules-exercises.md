# Topic 20: Modules - Exercises

## Overview

These exercises teach you to create modules, organize packages, and structure professional Python projects.

Use the [worked `study_log` package](01-modules-lecture.md#worked-lesson) to trace imports and run a package with `-m`. [Examples 1–3, 9–11, and 22](02-modules-examples.py) cover import forms, a local module, the main guard, and namespaces.

---

## Exercise 1: Creating a Simple Module

**Create a file `calculator.py` that:**
- Defines functions: add(), subtract(), multiply(), divide()
- Each function takes two numbers and returns result
- Create `main.py` that imports from calculator
- Calls each function and prints results

**Example:**
```
from calculator import add, subtract, multiply, divide
print(add(5, 3))       # 8
print(subtract(5, 3))  # 2
print(multiply(5, 3))  # 15
print(divide(6, 3))    # 2.0
```

**Concepts:** Creating modules, importing functions

---

## Exercise 2: Module with Constants

**Create a file `config.py` that:**
- Defines constants: MAX_USERS, DATABASE_URL, DEBUG_MODE
- Create `app.py` that imports these constants
- Uses constants in logic
- Shows how module-level constants work

**Example:**
```
from config import MAX_USERS, DEBUG_MODE
print(f"Max users: {MAX_USERS}")
if DEBUG_MODE:
    print("Debug mode active")
```

**Concepts:** Module constants, configuration management

---

## Exercise 3: Package Structure

**Create package structure:**
```
utilities/
  __init__.py
  math_utils.py    (add, subtract functions)
  string_utils.py  (upper, reverse functions)
```

**In main.py:**
- Import from utilities.math_utils
- Import from utilities.string_utils
- Use functions from each module

**Example:**
```
from utilities.math_utils import add
from utilities.string_utils import reverse

print(add(5, 3))
print(reverse("hello"))
```

**Concepts:** Packages, sub-modules, organization

---

## Exercise 4: Understanding `__init__.py`

**Create package structure:**
```
mylib/
  __init__.py      (import and expose core items)
  core.py          (define functions)
```

**In `__init__.py`:**
- Import core functions
- Make them available at package level
- Use from main.py

**Example:**
```
# mylib/__init__.py
from mylib.core import helper_function

# main.py
from mylib import helper_function
```

**Concepts:** Package initialization, exposure

---

## Exercise 5: Standard Library Exploration

**Write program that:**
- Uses at least 5 different standard library modules
- Shows practical usage of each
- Demonstrates real-world applications
- Explains what each module does

**Example modules:** math, random, datetime, os, json

**Concepts:** Standard library, module usage

---

## Exercise 6: Avoiding Name Collisions

**Create two modules with same function names:**
```
math_ops.py  (has add(), multiply())
string_ops.py (has add(), multiply())
```

**In main.py:**
- Import both modules
- Call both versions of add() without collision
- Show how to avoid confusion

**Concepts:** Namespace isolation, aliasing

---

## Exercise 7: The `__name__` Guard

**Create file `demo.py` with:**
- Functions that perform calculations
- Code in `if __name__ == "__main__":` block
- Create `main.py` that imports functions
- Show `__name__` guard prevents unwanted execution

**Example:**
```
# demo.py
def calculate():
    return 42

if __name__ == "__main__":
    print(calculate())  # Only runs if demo.py is main

# main.py
from demo import calculate
print(calculate())      # 42
```

Run `python demo.py` and `python main.py`. Each prints `42` once. Run `python -c "import demo"` to see that importing defines the function without invoking it.

---

## Exercise 8: Module with Class

**Create module `person_module.py`:**
- Defines Person class
- With __init__, methods, attributes
- Create main.py that imports class
- Creates and uses Person instances

**Example:**
```
# person_module.py
class Person:
    def __init__(self, name):
        self.name = name

# main.py
from person_module import Person
p = Person("Alice")
print(p.name)
```

**Concepts:** Classes in modules, importing classes

---

## Exercise 9: Module Aliasing

**Create multiple imports with aliases:**
- Import datetime as dt
- Import random as rand
- Import math as m
- Use each with their alias

**Example:**
```
import datetime as dt
import random as rand
import math as m

print(dt.datetime.now())
print(rand.randint(1, 10))
print(m.pi)
```

**Concepts:** Aliasing, import variety

---

## Exercise 10: Professional Project Structure

**Create project structure:**
```
my_project/
  my_package/
    __init__.py
    main.py
    utils.py
  main.py
  README.md
```

**Implement:**
- Put a reusable function in `my_package/utils.py` and import it in `my_package/main.py`
- Create a root `main.py` with a main guard that calls the package's entry function
- Write a README that shows how to run it. Check that importing the reusable function produces no output.

Add `tests/test_utils.py` after [Debugging and Testing](../Topic-21-debugging-testing/01-debugging-testing-lecture.md). When the project depends on another distribution, create `requirements.txt` and verify it in a fresh environment after [Virtual Environments and Dependencies](../Topic-22-environments-dependencies/01-environments-dependencies-lecture.md).

**Concepts:** Professional organization, project structure

---

## Challenge Exercises (Optional)

### Challenge 1: Create a Reusable Data Utilities Package
- Create package `data_utils` with multiple modules:
  - `validation.py` - validate emails, phone numbers, etc.
  - `formatting.py` - format dates, numbers, text
  - `conversion.py` - convert between data types
  - `__init__.py` - expose all utilities
- Verify each utility by importing it. Add a test suite after [Debugging and Testing](../Topic-21-debugging-testing/01-debugging-testing-lecture.md).
- Create README with usage examples
- Make it importable as: `from data_utils import validate_email`

### Challenge 2: Create a Game Package
- Structure as package:
  - `models/` - Player, Enemy, Item classes
  - `game.py` - game loop and logic
  - `config.py` - constants (MAX_HP, etc.)
  - `utils.py` - helper functions
- Implement proper imports
- Use config module throughout
- Import and exercise modules separately. Add automated tests after Topic 21.
- Create main.py that runs game

### Challenge 3: Package an HTML Extractor
- Start with a local HTML file containing `<title>Study notes</title>`
- Organize as package:
  - `scraper.py` reads the fixture and calls the parser and writer
  - `parser.py` extracts the text between the exact title tags in this fixture. Raise `ValueError` if a tag is absent.
  - `storage.py` writes the extracted text to a file
  - `config.py` supplies the input and output paths
- Run from the package's parent directory. Check that the output file contains `Study notes`.

### Challenge 4: Analyze and Document Existing Module
- Choose a standard library module (json, csv, re, etc.)
- Write comprehensive guide:
  - What the module does
  - Key functions/classes
  - 10+ practical examples
  - Common use cases
  - Best practices
- Organize as document with examples.py

---

## Tips for Success

1. **Start small:** One module before multiple
2. **Name clearly:** Module names describe contents
3. For the regular packages in these exercises, include `__init__.py`.
4. **Avoid circular imports:** Plan structure first
5. **Test each module:** Import and test separately
6. **Document code:** Add docstrings and comments
7. **Follow structure:** Professional structure matters

---

## Key Takeaways

After these exercises, you should:
- ✅ Create Python modules
- ✅ Organize modules into packages
- ✅ Use `__init__.py` properly
- ✅ Import efficiently
- ✅ Avoid name collisions
- ✅ Use standard library modules
- ✅ Understand entry points
- ✅ Structure professional projects
- ✅ Document and test modules
- ✅ Think in terms of reusable code


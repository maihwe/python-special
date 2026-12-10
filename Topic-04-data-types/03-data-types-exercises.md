# Topic 4: Data Types - Exercises

## Overview

These exercises build understanding of Python's type system. You'll identify types, understand why types matter, convert between them, and choose appropriate types for problems.

Use the [player record walkthrough](01-data-types-lecture.md#worked-lesson) for type choice and missing values. See [Examples 16, 17, 20, and 23](02-data-types-examples.py) for truthiness, conversion chains, `None`, and `isinstance()`.

---

## Exercise 1: Identify the Type

**Write a program that:**
- Creates variables of different types
- Uses `type()` to display each type
- Prints a summary of all types found

**Example output:**
```
Variable 'age' = 25
Type: <class 'int'>

Variable 'price' = 19.99
Type: <class 'float'>

Variable 'name' = Alice
Type: <class 'str'>

(and so on)
```

**Concepts:** type() function, basic types identification

---

## Exercise 2: Predict Type Results

**Write a program that:**
- Performs various operations
- Predicts the result type before running
- Displays whether prediction was correct

**Example:**
```
Operation: 5 + 3
Prediction: int
Actual: <class 'int'>
✓ Correct!

Operation: 5.0 + 3
Prediction: float
Actual: <class 'float'>
✓ Correct!
```

**Concepts:** Type promotion, operation results

---

## Exercise 3: Type Conversion Chain

**Write a program that:**
- Starts with a string
- Converts through multiple types
- Displays each step and type

**Example:**
```
Start: "42" (type: str)
After int(): 42 (type: int)
After float(): 42.0 (type: float)
After str(): "42.0" (type: str)
After bool(): True (type: bool)
```

**Concepts:** Sequential conversions, type() verification

---

## Exercise 4: Boolean Truthiness

**Write a program that:**
- Tests various values with bool()
- Categorizes them as truthy or falsy
- Displays the pattern

**Example:**
```
Testing truthiness:
0 → False (Falsy: zero)
1 → True (Truthy: non-zero)
"" → False (Falsy: empty string)
"text" → True (Truthy: non-empty)
None → False (Falsy: missing value)
False → False (Falsy: Boolean false)
```

**Concepts:** Boolean conversion, truthiness rules

---

## Exercise 5: Type Mismatch - Understanding Errors

**Write a program that:**
- Runs `5 + 3` and `5 + 3.0` and displays each result and its type
- Tries `"5" + 3` separately and reads the `TypeError`
- Converts `"5"` explicitly and reruns the addition

**Example:**
```
VALID:
5 + 3 = 8 ✓ (int + int)
5 + 3.0 = 8.0 ✓ (int + float)

INVALID:
"5" + 3 = Error ✗ (str + int)
SOLUTION: int("5") + 3 = 8 ✓
```

**Concepts:** Type compatibility, error prevention

---

## Exercise 6: Choosing Data Types

**Write a program that:**
- Displays real-world data examples
- Recommends the best type for each
- Explains why

**Example:**
```
Age: 25
Best type: int
Reason: whole number, no decimals

Temperature: 19.99°C
Best type: float
Reason: an approximate measurement with a fractional part

Is student: True
Best type: bool
Reason: yes/no value
```

**Concepts:** Type selection, design decisions

---

## Exercise 7: Type Checking with isinstance()

**Write a program that:**
- Checks the exact type with `type(value) is int`
- Checks the type and its subclasses with `isinstance(value, int)`
- Compares the answers for `42` and `True`

**Example:**
```
value = 42

Using type():
type(value) is int → True

Using isinstance():
isinstance(value, int) → True

value = True
type(value) is int → False
isinstance(value, int) → True
```

**Concepts:** isinstance(), type checking

---

## Exercise 8: Conversion and Validation

Read text with `input()`, call `int()`, and display the result and its type when the conversion works. In a separate run, try `abc` and identify the exception. Use the `try` and `except ValueError` pattern from [Type Conversion](../Topic-06-type-conversion/01-type-conversion-lecture.md#worked-lesson) to add the friendly error path shown here.

**Example:**
```
Enter a number: abc
✗ Cannot convert "abc" to integer
Reason: not a valid number

Try: Enter a number: 42
✓ Successfully converted to 42
```

**Concepts:** try/except, error messages

---

## Exercise 9: Real-World Data Types

**Write a program that:**
- Models a real object with multiple data types
- Shows each property and its type
- Demonstrates operations on each type

**Example: Student Record**
```
Name: Alice (str)
Age: 20 (int)
GPA: 3.8 (float)
Active: True (bool)
Graduation: None (NoneType)

Operations:
- Concatenate name: "Student: " + "Alice"
- Calculate age next year: 20 + 1
- Increase GPA: 3.8 + 0.1
```

**Concepts:** Multiple types in one program

---

## Exercise 10: Type Flow Diagram

**Write a program that:**
- Shows how types flow through a calculation
- Displays type at each step
- Explains conversions

**Example: E-commerce**
```
price_text = "19.99" (str)
↓ float()
price = 19.99 (float)
↓ * 3 (quantity)
total = 59.97 (float)
↓ f-string with .2f
display = "$59.97" (str)
↓ print()
Output: $59.97
```

**Concepts:** Type transformation pipeline

---

## Challenge Exercises (Optional)

### Challenge 1: Type Converter
After [Type Conversion](../Topic-06-type-conversion/01-type-conversion-lecture.md), accept text and a target type of `int` or `float`. Report conversion failures with the original input. Try `"42.5"` with both targets.

### Challenge 2: Type Statistics
After [For Loops](../Topic-12-for-loops/01-for-loops-lecture.md) and [Dictionaries](../Topic-14-dictionaries/01-dictionaries-lecture.md#worked-lesson), count the exact types in `[1, True, "1", None, 2]`. The count for `int` should be `2` and the other types should each count once.

### Challenge 3: Smart Conversion
Try `int()` first, then `float()`, then keep the original text if both conversions fail. Follow the conversion handling in [Topic 6](../Topic-06-type-conversion/01-type-conversion-lecture.md#worked-lesson) and check `"42"`, `"42.5"`, and `"apple"`.

### Challenge 4: Type Safety Checker
Review code and identify potential type errors before running.

---

## Tips for Success

1. **Use type():** Always verify what type a value is
2. **Understand operations:** Each type supports different operations
3. **Plan conversions:** Convert early, before using data
4. **Handle errors:** Use try/except for uncertain conversions
5. **Choose wisely:** Pick the right type for the job

---

## Key Takeaways

After these exercises, you should understand:
- ✅ Python's basic types (int, float, str, bool, None)
- ✅ How to identify types with type()
- ✅ Why types matter for operations
- ✅ How to convert between types
- ✅ What types are appropriate for different data
- ✅ How to handle type mismatches


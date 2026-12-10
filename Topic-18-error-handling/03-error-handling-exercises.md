# Topic 18: Error Handling - Exercises

## Overview

These exercises teach you to use try/except/finally blocks, handle different exception types, and write robust, defensive programs that recover from errors gracefully.

Use the [worked row parser and traceback](01-error-handling-lecture.md#worked-lesson) to separate conversion, validation, and error reporting. [Examples 2, 4–8, 16, and 19–22](02-error-handling-examples.py) show specific handlers, cleanup, fallback, retry, and per-item recovery.

---

## Exercise 1: Basic Try/Except

**Write a program that:**
- Attempts to convert user input to integer
- Catches ValueError if conversion fails
- Displays error message and uses default value
- Shows converted number

**Example:**
```
Enter a number: abc
Error: Not a valid number!
Using default: 0
```

**Concepts:** Try/except, ValueError, error recovery

---

## Exercise 2: Multiple Exception Types

**Write a program that:**
- Attempts each operation in a separate `try` block, or runs each in its own function call inside a loop. Once a statement raises, Python skips the rest of that `try` block.
- Catches different exception types
- Handles each type differently
- Shows specific error messages

**Example:**
```
Accessing list[10]: IndexError caught
Accessing dict[key]: KeyError caught
Dividing by 0: ZeroDivisionError caught
```

**Concepts:** Multiple except blocks, specific exceptions

---

## Exercise 3: Finally Clause

**Write a program that:**
- Creates a practice file with the text `123` and opens it for reading
- Tries to convert the contents to an integer and closes the file in `finally`
- Runs again with `oops` as the file contents, catches the conversion error, and verifies that `file.closed` is `True` in both runs

**Example:**
```
Opening file...
Processing content...
Closing file (in finally)
Done!
```

**Concepts:** Finally clause, resource cleanup

---

## Exercise 4: Else Clause

**Write a program that:**
- Attempts conversion
- Has an `except ValueError` block for invalid text
- Has else block (runs on success)
- Shows both paths

**Example:**
```
Try 1: Convert "123"
Success: Converted to 123
Squared: 15129

Try 2: Convert "abc"
Failed to convert
```

**Concepts:** Else clause, success path

---

## Exercise 5: Input Validation Loop

**Write a program that:**
- Repeatedly asks for input
- Accepts whole-number ages from `0` through `150`
- Catches ValueError on invalid input
- Continues until valid
- Shows final result

**Example:**
```
Enter age: abc
Invalid: Not a number!
Enter age: -5
Invalid: Age must be from 0 to 150!
Enter age: 25
Valid: Age is 25
```

**Concepts:** Validation loops, exception recovery

---

## Exercise 6: Raising Custom Exceptions

**Write a program that:**
- Defines `RegistrationError` as a subclass of `ValueError`
- Raises it when a sample registration value is shorter than eight characters
- Catches and handles custom exception
- Shows error message

**Example:**
```
Creating account...
RegistrationError: Password too short!
Invalid registration data
```

**Concepts:** Custom exceptions, raising, validation

---

## Exercise 7: Defensive Programming

**Write a program that:**
- Implements defensive function
- Checks preconditions
- Raises appropriate exceptions
- Catches and handles errors

**Example:**
```
Process [1, 2, 3]: Success
Process []: ValueError: Empty list!
```

**Concepts:** Defensive programming, preconditions

---

## Exercise 8: Graceful Degradation

**Write a program that:**
- Reads a JSON object from `config.json` when present. Try `{"debug": false, "port": 9000}`.
- Uses `{"debug": True, "port": 8000}` when opening the file raises `FileNotFoundError`
- Shows both paths
- Demonstrates fallback behavior

**Example:**
```
Loading config.json...
File not found!
Using default configuration
Config: {'debug': True, 'port': 8000}
```

**Concepts:** Error handling, graceful fallbacks

---

## Exercise 9: Exception in Loop

**Write a program that:**
- Processes list of values
- Some valid, some invalid
- Catches exceptions per item
- Continues on error
- Shows results

**Example:**
```
Processing: ["10", "abc", "20", "xyz", "30"]
Skipped: abc
Skipped: xyz
Valid: [10, 20, 30]
```

**Concepts:** Loop error handling, continuation

---

## Exercise 10: Context Manager (With Statement)

**Write a program that:**
- Opens file with with statement
- Uses `int(file.read())` with a known test file to demonstrate a runtime error inside `with`
- Catches `ValueError` outside `with` and checks that `file.closed` is `True`
- Explains how the `with` block performs the same cleanup as the `finally` block in Exercise 3

**Example:**
```
With statement opens file
Processing content
Caught ValueError
File closed: True
```

**Concepts:** With statement, resource management, context managers

---

## Challenge Exercises (Optional)

### Challenge 1: Robust Calculator
- Implement calculator with operations
- Validate inputs (type, range)
- Handle division by zero
- Raise custom exceptions for errors
- Keep running until user exits
- Handle all error types gracefully

### Challenge 2: Data Parser
- Read file with mixed valid/invalid data
- Parse each line (may fail)
- Log errors with line numbers
- Collect valid data only
- Generate report with success/failure counts
- Create error summary

### Challenge 3: Retry Mechanism
- Implement function with retry logic
- Attempt operation up to N times
- Log each attempt
- Catch only a simulated temporary failure, as in Example 19. Use delays of `1`, `2`, and `4` seconds between attempts for a four-attempt limit. In a test, record the requested delays instead of sleeping.
- Give up after max retries
- Return result or None

### Challenge 4: Error Recovery System
- Create multi-level error handling
- Handle specific exceptions one way
- Handle generic exceptions differently
- Log all errors
- Provide user-friendly messages
- Continue operation where possible
- Maintain application state

---

## Tips for Success

1. **Catch specific, not generic:** Avoid bare `except:` or `except Exception:`
2. **Use finally for cleanup:** Always close resources
3. **Raise early:** Check preconditions at function start
4. **Custom exceptions:** Define for domain-specific errors
5. **Log errors:** Record what went wrong
6. **Provide recovery:** Don't just crash, handle gracefully
7. **Test error paths:** Test what happens when things fail

---

## Key Takeaways

After these exercises, you should:
- ✅ Use try/except/finally blocks
- ✅ Catch specific exception types
- ✅ Use else for success path
- ✅ Raise custom exceptions
- ✅ Implement defensive programming
- ✅ Write input validation loops
- ✅ Handle file operations safely
- ✅ Use with statement
- ✅ Implement graceful degradation
- ✅ Build robust error recovery


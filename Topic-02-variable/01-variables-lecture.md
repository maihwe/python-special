# Topic 2: Variables - Storing and Naming Data

## Goal

**Bind names to values, read those bindings in expressions, and trace how reassignment changes program state.**

---

## Worked lesson

### Track an inventory count one assignment at a time

A store starts with 12 notebooks, receives 5, then sells 3. Preserve the opening count so the program can report the net change. Use names that include units when a quantity could be ambiguous, such as `shipping_cost_cents` or `elapsed_minutes`.

```python
notebooks_in_stock = 12
opening_stock = notebooks_in_stock
notebooks_in_stock = notebooks_in_stock + 5
notebooks_sold = 3
notebooks_in_stock -= notebooks_sold
net_change = notebooks_in_stock - opening_stock

print(f"Opening stock: {opening_stock}")
print(f"Closing stock: {notebooks_in_stock}")
print(f"Net change: {net_change:+d}")
```

```text
Opening stock: 12
Closing stock: 14
Net change: +2
```

| Statement just executed | `opening_stock` | `notebooks_in_stock` | `net_change` |
| --- | --- | --- | --- |
| `notebooks_in_stock = 12` | Unbound | `12` | Unbound |
| `opening_stock = notebooks_in_stock` | `12` | `12` | Unbound |
| `notebooks_in_stock = notebooks_in_stock + 5` | `12` | `17` | Unbound |
| `notebooks_in_stock -= notebooks_sold` | `12` | `14` | Unbound |
| `net_change = notebooks_in_stock - opening_stock` | `12` | `14` | `2` |

On the third assignment, Python reads the current stock, computes `12 + 5`, and binds `notebooks_in_stock` to `17`. `opening_stock` still refers to `12`. With integer operands, `-=` computes the difference and rebinds the name on the left.

### Use assignment and comparison for different jobs

```python
score = 8
print(score == 10)  # False
score = score + 2
print(score == 10)  # True
```

An expression using `==` produces a Boolean result. An assignment changes a binding. Try changing the opening stock to `0` in the inventory script and predict the closing stock before you run it. It should be `2`. Moving `opening_stock = notebooks_in_stock` after the delivery would make the reported net change `-3`, because the baseline would include the delivery.

**Check your understanding.** In [the shopping cart exercise](03-variables-exercises.md#exercise-7-shopping-cart), use one name for the tax rate and another for the amount of tax. Explain which values would need to be recalculated if the rate changed after the total was computed.

---

## Why This Matters - The Real Problem

Topic 1 let you display static text. But that's useless for real programs.

Real programs need to **work with changing data**:
- Calculate a student's grade (data: test scores)
- Track a bank balance (data: account balance)
- Manage inventory (data: item quantities)
- Play a game (data: player health, score, position)

Without variables, you'd have to hardcode everything:

```python
print("Student 1 average:", (85 + 92 + 88) / 3)
print("Student 2 average:", (90 + 95 + 87) / 3)
print("Student 3 average:", (78 + 85 + 80) / 3)
# ... this is nightmare code
```

With variables, you organize data meaningfully:

```python
student1_score1 = 85
student1_score2 = 92
student1_score3 = 88
student1_average = (student1_score1 + student1_score2 + student1_score3) / 3
print(f"Student 1 average: {student1_average}")
```

Variables are the **foundation of all programming**. Without them, you can't build anything real.

---

## Mental Model 1: Names and objects

`age = 25` binds the name `age` to the integer object `25`. When Python evaluates `print(age)`, it looks up `age` and passes the object it finds to `print`. A **namespace** is a mapping from names to objects. The top level of a script has its own namespace.

---

## Mental Model 2: Reassignment and shared references

`previous_age = age` evaluates `age` and binds `previous_age` to that same object. Reassigning `age` to `26` changes one binding.

```text
After previous_age = age     After age = 26
age ───────────┐              age ──────────────> 26
               ├──> 25
previous_age ──┘              previous_age ─────> 25
```

These arrows show the bindings Python code can observe. [The lists lecture](../Topic-13-lists/01-lists-lecture.md) shows what happens when two names refer to a shared object whose contents can change.

---

## Mental Model 3: Variable Names Are Human Labels (Not Data)

This is critical to understand: **Variable names are for humans, not the computer.**

The name `age` is meaningless to the computer. It's just a label we created.

```python
age = 25
years_old = 25
a = 25
x = 25
```

All of these store the exact same number (25) in memory. The computer doesn't care which label you use.

But **naming matters for humans**:

```python
# Good names - crystal clear
student_gpa = 3.8
account_balance = 1500.50
is_logged_in = True
items_in_cart = 5

# Bad names - confusing
a = 3.8
b = 1500.50
c = True
d = 5

# Terrible names - meaningless
x = 3.8
y = 1500.50
z = True
w = 5
```

Imagine reading code six months later:
- `student_gpa = 3.8` → Crystal clear what this is
- `x = 3.8` → What is x? Is it important? How is it used?

**Variable naming is your communication with future programmers (including your future self).**

Professional code prioritizes readability because:
1. Most time is spent reading code, not writing it
2. Code is read by humans, even if executed by computers
3. Good names prevent bugs
4. Good names make maintenance easier

---

## Mental Model 4: Data Types - Different Kinds of Data (Type System)

Different types of data behave differently.

```python
age = 25              # Integer - whole number
gpa = 3.85           # Float - decimal number
name = "Alice"       # String - text
is_student = True    # Boolean - true/false
```

**Why types matter:**

```python
# Numbers can do math
price = 19.99
quantity = 5
total = price * quantity  # 99.95 (math works)

# Text cannot (it's different)
price_text = "19.99"
quantity_text = "5"
total = price_text * quantity_text  # ERROR - can't multiply text
```

Each type has different rules:

**Numbers (int, float):**
- Can do math: +, -, *, /, //, %, **
- Can compare: >, <, ==, !=
- Can convert to other types

**Strings (text):**
- Can concatenate (join): "Hello" + " " + "World" = "Hello World"
- Can repeat: "Ha" * 3 = "HaHaHa"
- Can access characters: "Hello"[0] = "H"
- Can check length: len("Hello") = 5

**Booleans (True/False):**
- Can combine with logic: True and False = False
- Used in conditions: if is_student: ...
- Result of comparisons: age > 18 = True or False

`type(name)` reports the type of the object currently bound to the name.

```python
age = 25
print(type(age))  # <class 'int'> - it's an integer

age = "25"
print(type(age))  # <class 'str'> - now it's a string!
```

A name can be rebound to an object of a different type.

```python
value = 42           # integer
value = "42"         # now a string
value = [4, 2]       # now a list
value = True         # now a boolean
```

This flexibility is powerful but also error-prone. Always know what type you're working with.

---

## Mental Model 5: Variable Assignment - The Equals Sign (Assignment Model)

The `=` sign in programming is NOT "equals" (like in math).

Assignment binds the name on the left to the value of the expression on the right.

```python
age = 25  # Bind age to the integer 25
```

**Right side executes first:**

```python
x = 5 + 3  # Python calculates: 5 + 3 = 8
           # Then stores: x = 8
           # NOT: x = 5 + 3 (stores the math expression)
```

**You can reassign:**

```python
age = 25
print(age)  # 25

age = 30    # Rebind age to 30
print(age)  # 30
```

**You can use old value to create new:**

```python
age = 25
age = age + 1  # Read: take current age (25), add 1, store back
print(age)     # 26
```

This is different from math where you can't solve `x = x + 1`.

In programming, it's normal:
1. Read current value of x
2. Calculate x + 1
3. Store result back in x

---

## Mental Model 6: Variable Scope - Where Variables Live (Scope Model)

A variable only exists in certain parts of your program.

**Module scope** covers names defined at the top level of a Python file. A function in that module can also read those names.
```python
age = 25  # Defined at top level

print(age)  # Can use it here
```

**Function scope** covers names local to a function call. An ordinary `if` or `for` block keeps assignments in the surrounding scope. [The functions lecture](../Topic-16-functions/01-functions-lecture.md) shows examples of local scope.

For now, understand: **Variables are created where you define them, exist after definition.**

```python
print(x)  # ERROR - x doesn't exist yet
x = 5
print(x)  # Works - x now exists
```

---

## Mental Model 7: Reassignment tracks state

Variables are called "variables" because they **vary**.

Unlike constants, variables can change throughout your program:

```python
balance = 1000
print(f"Starting balance: {balance}")

balance = balance - 50  # Withdraw
print(f"After withdrawal: {balance}")

balance = balance + 200  # Deposit
print(f"After deposit: {balance}")
```

Each time you assign a new value, the variable changes.

This is powerful because it lets programs respond to events:
- User clicks a button → variable changes
- Time passes → variable updates
- Calculation completes → variable stores result
- Data arrives → variable receives it

The numbers in this example are immutable. Each assignment changes which number `balance` refers to. The term **mutation** describes a change to the contents of an object itself, such as adding an item to a list.

---

## Mental Model 8: Naming Conventions - Python Culture (Style Model)

Python has style guidelines (PEP 8) that the community follows.

```python
# Good Python style
student_name = "Alice"
student_gpa = 3.8
is_graduated = False
item_count = 5

# Bad style (but still works)
StudentName = "Alice"      # CamelCase (not Python style)
student_Name = "Alice"     # Mixed (confusing)
STUDENT_NAME = "Alice"     # ALL_CAPS (reserved for constants)
studentname = "Alice"      # No separator (hard to read)
```

Python conventions:
- **Lowercase with underscores:** `student_name`, `account_balance`, `is_active`
- **Only UPPERCASE for constants:** `PI = 3.14159`, `MAX_USERS = 1000`
- **Clear, descriptive names:** `age` not `a`, `price` not `p`

**Why follow conventions?**
1. Other Python programmers expect it
2. Makes code readable
3. Professional teams enforce it
4. Many tools check for it

---

## Common Confusion Points (Deep Dives)

### Confusion 1: "What's the Difference Between Variable Name and Value?"

**The question:** When I write `age = 25`, what's `age` and what's `25`?

**The answer:**
- `age` is the **variable name**.
- `25` is the **value** it refers to.

```text
age = 25
│     │
│     └─ Value (the number stored)
└─ Name (the label)
```

When you use the variable:
```python
print(age)  # Use the name "age"
            # Python looks it up, finds value 25
            # Displays: 25
```

When you use the value:
```python
print(25)   # Use the value directly
            # Displays: 25
```

Both produce the same output, but work differently:
```python
print(age)   # Lookup → retrieval → display
print(25)    # Direct → display
```

### Confusion 2: "What Happens to Old Values When I Reassign?"

**The question:** If I do `x = 5` then `x = 10`, where does 5 go?

After rebinding `x`, reading it gives `10`. Any other name already bound to `5` can still be used to read `5`.

If you need the old value, save it first:

```python
x = 5
old_x = x   # Save it
x = 10

print(old_x)  # 5 (we saved it, so we can use it)
print(x)      # 10
```

### Confusion 3: "Can Variable Names Have Spaces?"

**The question:** Why not `my age = 25` instead of `my_age = 25`?

**The answer:** Python syntax doesn't allow spaces in names.

```python
my age = 25      # SYNTAX ERROR
my_age = 25      # Correct - use underscore
myage = 25       # Also correct, but less readable
my-age = 25      # ERROR - hyphens not allowed (except subtraction)
```

This is because Python uses spaces to separate tokens:

```python
my age = 25
│  │
├─ token 1: my (variable name?)
└─ token 2: age (another name? math operation?)
   
Confusing! So Python disallows it.
```

With underscores:
```python
my_age = 25
│      │
└ One token: the variable name my_age
```

Clear and unambiguous.

### Confusion 4: What determines which operations work?

**The question:** Why can't I just store anything anywhere?

Python uses the types of the operands to decide which operations are supported.

```python
# A name can refer to objects of different types:
age = 25          # number
age = "25"        # string
age = [2, 5]      # list
age = {"years": 25}  # dictionary

# Later in code:
result = age + 10  # What does this mean?
                   # If age is 25: result is 35
                   # If age is "25": ERROR
                   # If age is [2,5]: ERROR
                   # If age is dict: ERROR
```

Types help prevent bugs:

```python
age = 25  # clearly a number
result = age + 10  # makes sense
print(result)  # 35
```

Use names such as `age_text` and `age_years` when you keep both the raw string and the converted number. This makes each name's intended type clear.

### Confusion 5: "What's the Difference Between `=` and `==`?"

**The question:** I see both in code. Aren't they the same?

**The answer:** Completely different!

```python
age = 25        # Assignment (store value)
age == 25       # Comparison (test if equal)
```

- `=` : **One equals sign** = assignment (stores value)
- `==` : **Two equals signs** = comparison (tests if equal, returns True/False)

```python
x = 5           # x now contains 5

if x == 5:      # Test: does x equal 5?
    print("Yes")  # Yes, it does

if x == 10:     # Test: does x equal 10?
    print("No")   # No, x is still 5
```

This is a common source of bugs (using `=` when you meant `==`).

---

## Trace a name lookup and binding

```python
age = 25
age = age + 1
print(age)
```

1. The first line binds `age` to the integer `25`.
2. The second line reads the existing binding, computes `26`, and rebinds `age` to that value.
3. The last line looks up the updated binding and passes `26` to `print`.

---

## Real-World Variables (Why They Matter)

Variables are everywhere in real programs:

**Video game:**
```python
player_x = 100          # Player position
player_y = 200
player_health = 100     # Game state
player_score = 0
enemy_position_x = 500
enemy_position_y = 150
enemy_health = 50
game_running = True
```

**Bank app:**
```python
account_holder = "Alice"
account_number = "123456789"
balance = 5000.00
transaction_date = "2026-09-01"
transaction_amount = 250.00
transaction_type = "withdrawal"
```

**Temperature sensor:**
```python
current_temp = 23.5      # Celsius
is_too_hot = False
warning_threshold = 30
alarm_triggered = False
```

All of these work with variables to track state (what's happening right now).

---

## Summary - The Big Picture

**What you learned:**
1. Names refer to objects with values and types.
2. Evaluating a name looks up its binding in scope.
3. Python evaluates an assignment's right-hand side before binding the target.
4. Two names can refer to the same object.
5. Reassignment changes a binding.
6. Assignment `=` differs from comparison `==`
7. Following naming conventions matters for code quality

**Why this matters:**
- Variables are the foundation of all programming
- Without them, programs can't track state
- Good variable names make code readable
- Tracing bindings helps explain how values change during execution
- Types provide structure and catch errors

**What's next:**
Now you can store data. But what if you want data from the user?

Topic 3 teaches **input()** - how to get data from people, not just hardcode it.

---

## What You Should Be Able To Do Now

✅ Create variables and assign values
✅ Trace which values are available to a name at each step
✅ Use meaningful variable names
✅ Know the type of a variable
✅ Change variables (reassignment)
✅ Use variables in calculations
✅ Understand assignment vs. comparison
✅ Explain what happens when you create a variable
✅ Predict output of variable operations


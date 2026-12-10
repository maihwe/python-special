# Topic 7: Arithmetic - Exercises

## Overview

These exercises build from simple calculations to complex real-world scenarios. Each exercise reinforces arithmetic operators, order of operations, and practical problem-solving with math.

Use the [carton walkthrough](01-arithmetic-lecture.md#worked-lesson) for quotient and remainder. [Examples 12–14 and 20–22](02-arithmetic-examples.py) show the temperature, average, compound interest, loan, BMI, and tip calculations with known inputs.

---

## Exercise 1: Simple Arithmetic

**Write a program that:**
- Asks for two integers, with a nonzero second number
- Performs all basic operations (+, -, *, /)
- Displays all results, formatting division to three decimal places

**Example interaction:**
```
First number: 10
Second number: 3
10 + 3 = 13
10 - 3 = 7
10 * 3 = 30
10 / 3 = 3.333
```

**Concepts:** Basic operators, multiple operations

---

## Exercise 2: Order of Operations

**Write a program that:**
- Shows an expression with mixed operators
- Calculates result step by step
- Explains which operation happens first

**Example:**
```
Expression: 2 + 3 * 4
Step 1: Multiplication first (3 * 4 = 12)
Step 2: Then addition (2 + 12 = 14)
Result: 14
```

**Concepts:** PEMDAS, operator precedence

---

## Exercise 3: Even or Odd

**Write a program that:**
- Asks for a number
- Uses modulo to determine if even or odd
- Displays the result with explanation

**Example interaction:**
```
Enter a number: 15
15 % 2 = 1
15 is ODD

Enter a number: 24
24 % 2 = 0
24 is EVEN
```

`n % 2` is the arithmetic result. Use `if`/`else` for the text label after [If/Else](../Topic-09-if-else/01-if-else-lecture.md), or follow the preview in Example 4 of the companion script.

---

## Exercise 4: Temperature Conversion

**Write a program that:**
- Asks for temperature in Celsius
- Converts to Fahrenheit (F = C × 9/5 + 32)
- Displays both values

**Example interaction:**
```
Celsius: 25
Fahrenheit: 77.0

Celsius: 0
Fahrenheit: 32.0
```

**Concepts:** Formula implementation, float conversion

---

## Exercise 5: Average Calculator

**Write a program that:**
- Asks for three test scores
- Adds the scores and divides by three
- Displays the average to two decimal places

**Example interaction:**
```
Test 1: 85
Test 2: 92
Test 3: 78
Average: 85.00
```

**Concepts:** Sum and division, averaging

After [Comparisons](../Topic-08-comparison/01-comparisons-lecture.md), check whether the average is at least `70`. With branches, display `Status: PASS` or `Status: FAIL`.

---

## Exercise 6: Percentage Discount

**Write a program that:**
- Asks for original price
- Asks for discount percentage
- Calculates discount amount and final price
- Displays breakdown

**Example interaction:**
```
Original price: 50.00
Discount (%): 20
Discount amount: $10.00
Final price: $40.00
```

**Concepts:** Percentage calculation, multi-step arithmetic

---

## Exercise 7: Compound Interest

**Write a program that:**
- Asks for principal, interest rate, and years
- Converts the interest percentage to a decimal rate and calculates `principal * (1 + rate) ** years`
- Displays the final amount and interest earned, each to two decimal places

**Example interaction:**
```
Principal: 1000
Interest rate (%): 5
Years: 10
Final amount: $1628.89
Interest earned: $628.89
```

**Concepts:** Exponents, formula application

---

## Exercise 8: BMI Calculator

**Write a program that:**
- Asks for weight in kilograms and a positive height in meters
- Calculates `weight / height ** 2` and displays it to one decimal place

**Example interaction:**
```
Weight (kg): 70
Height (m): 1.75
BMI: 22.9
```

After [If/Else](../Topic-09-if-else/01-if-else-lecture.md), add the categories shown in Example 21. Use the unrounded BMI. Values below `18.5` are `Underweight`, values from `18.5` to below `25` are `Normal`, values from `25` to below `30` are `Overweight`, and values of `30` or more are `Obese`.

---

## Exercise 9: Tip Calculator

**Write a program that:**
- Asks for bill amount
- Asks for tip percentage
- Calculates tip and total
- Repeats the same calculation for `15`, `18`, `20`, and `25` percent. Use separate calculations or, after [For Loops](../Topic-12-for-loops/01-for-loops-lecture.md), loop over the four percentages.

**Example interaction:**
```
Bill amount: $45.00
Tip percentage: 20
Tip: $9.00
Total: $54.00

Other options:
15%: $6.75 → $51.75
18%: $8.10 → $53.10
20%: $9.00 → $54.00
25%: $11.25 → $56.25
```

**Concepts:** Loops, percentage calculations, formatting

---

## Exercise 10: Complex Calculation - Loan Payment

**Write a comprehensive program that:**
- Asks for a loan amount, annual interest percentage, and a positive number of years
- Divides the percentage by 100 and multiplies principal, decimal annual rate, and years to get simple interest
- Calculates total to pay
- Calculates monthly payment
- Displays full breakdown

**Example interaction:**
```
Loan amount: $10000
Annual interest rate (%): 6
Loan period (years): 5
Interest: $3000.00
Total to pay: $13000.00
Monthly payment: $216.67
```

**Concepts:** Multi-step calculations, real-world formulas

---

## Challenge Exercises (Optional)

### Challenge 1: Quadratic Formula
Calculate the real roots of `ax² + bx + c = 0` for coefficients with `a != 0` and `b**2 - 4*a*c >= 0`. Let `root` be the square root of the discriminant. Compute `(-b + root) / (2*a)` and `(-b - root) / (2*a)`. With `a = 1`, `b = -5`, and `c = 6`, the roots are `3` and `2`.

### Challenge 2: Fibonacci Sequence
For an integer `n` from `0` to `20`, let `phi = (1 + 5 ** 0.5) / 2` and estimate the nth Fibonacci number with `round(phi ** n / 5 ** 0.5)`. Check that positions `0`, `1`, and `6` produce `0`, `1`, and `8`. This approximation gives those results and works over the stated range.

### Challenge 3: Distance Calculator
Calculate distance between two points using Pythagorean theorem.

### Challenge 4: Loan Amortization
After [While Loops](../Topic-11-while-loops/01-while-loops-lecture.md), split each payment into interest and principal. Start with `1200`, a monthly rate of `0.01`, and a payment of `110`. The first interest charge is `12`, so the first payment reduces the balance by `98`. Each month cap the payment at balance plus interest, then stop when the balance reaches zero. Specify how you round to cents.

---

## Tips for Success

1. **Break it down:** Use multiple variables for clarity
2. **Order matters:** Be careful with order of operations
3. **Test edge cases:** What if numbers are zero or negative?
4. **Format output:** Use f-strings with decimal places for money
5. **Use parentheses:** They make complex formulas clearer

---

## Key Takeaways

After these exercises, you should:
- ✅ Use arithmetic operators correctly
- ✅ Understand order of operations
- ✅ Apply formulas to real problems
- ✅ Handle decimal calculations
- ✅ Build multi-step calculations
- ✅ Format numerical output professionally


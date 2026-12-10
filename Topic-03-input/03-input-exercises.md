# Topic 3: Input - Exercises

## Overview

These exercises build from simple input to realistic programs. Each exercise reinforces the key concepts: `input()` returns strings, you must convert for math, and users can type anything.

Use the [delivery estimate walkthrough](01-input-lecture.md#worked-lesson) and [Examples 1–6](02-input-examples.py) to trace prompts and conversions. For this first pass, supply inputs in the requested format. The follow-ups on grades and speed use branches from [If/Else](../Topic-09-if-else/01-if-else-lecture.md).

---

## Exercise 1: Simple Greeting

**Write a program that:**
- Asks the user for their name
- Displays a personalized greeting

**Example interaction:**
```
Enter your name: Alice
Hello, Alice! It's nice to meet you.
```

**Concepts:** Basic input, displaying results

---

## Exercise 2: Age Calculation

**Write a program that:**
- Asks the user for their birth year
- Subtracts the birth year from the fixed reference year `2024`
- Displays the age they reach during that year

**Example interaction:**
```
What year were you born? 2000
In 2024 you turn 24.
```

**Concepts:** String to integer conversion, basic math

---

## Exercise 3: Rectangle Area

**Write a program that:**
- Asks the user for the length and width of a rectangle
- Calculates the area
- Displays the result

**Example interaction:**
```
Length (meters): 5
Width (meters): 3
Area: 15 square meters
```

**Concepts:** Multiple numeric inputs, multiplication

---

## Exercise 4: Temperature Conversion

**Write a program that:**
- Asks the user for temperature in Celsius
- Converts to Fahrenheit using: F = (C × 9/5) + 32
- Displays both values

**Example interaction:**
```
Temperature in Celsius: 0
0°C = 32°F

Temperature in Celsius: 25
25°C = 77°F
```

**Concepts:** Float conversion, formula application

---

## Exercise 5: Currency Converter

**Write a program that:**
- Asks the user for an amount in dollars
- Asks for exchange rate (dollars to another currency)
- Calculates the converted amount
- Displays the result

**Example interaction:**
```
Amount in USD: 100
Exchange rate (USD to EUR): 0.92
100 USD = 92 EUR
```

**Concepts:** Multiple float inputs, exchange rate calculation

---

## Exercise 6: Read a Test Score

**Write a program that:**
- Asks the user for a whole-number score from 0 to 100
- Converts the score with `int()` and displays the score and the points needed to reach 100

**Example interaction:**
```
Enter your score: 85
Score: 85/100
Points to 100: 15
```

After [If/Else](../Topic-09-if-else/01-if-else-lecture.md#worked-lesson), add a letter grade. Use A for 90–100, B for 80–89, C for 70–79, D for 60–69, and F for 0–59. A score of `85` should display `Your grade: B`.

---

## Exercise 7: Three Test Average

**Write a program that:**
- Asks the user for three test scores
- Calculates the average
- Displays the average to two decimal places

**Example interaction:**
```
Test 1 score: 85
Test 2 score: 92
Test 3 score: 78
Average: 85.00
```

After [Comparisons](../Topic-08-comparison/01-comparisons-lecture.md), display the result of `average >= 70` as a Boolean. Use [If/Else](../Topic-09-if-else/01-if-else-lecture.md) when you want to display `Status: PASS` or `Status: FAIL`.

---

## Exercise 8: Simple Shopping Cart

**Write a program that:**
- Asks for the price of an item
- Asks for the quantity
- Asks for tax rate (as percentage)
- Calculates total with tax
- Displays itemized breakdown

**Example interaction:**
```
Item price: 19.99
Quantity: 3
Tax rate (%): 8.5
Subtotal: 59.97
Tax: 5.10
Total: 65.07
```

**Concepts:** Multiple calculations, formatting currency

---

## Exercise 9: Distance and Speed Calculator

**Write a program that:**
- Asks for distance traveled (km)
- Asks for time taken in hours, using a positive value
- Calculates and displays average speed

**Example interaction:**
```
Distance (km): 150
Time (hours): 2.5
Average speed: 60.0 km/h
```

After [If/Else](../Topic-09-if-else/01-if-else-lecture.md), classify the speed as `Slow` below 50 km/h, `Normal` from 50 to 100 inclusive, and `Fast` above 100. The sample speed should produce `Classification: Normal`.

---

## Exercise 10: Personal Info Summary

**Write a comprehensive program that:**
- Asks for: name, age, city, favorite color, is student (yes/no)
- Converts age to an integer so the program can calculate next year's age. Keeps the yes/no answer as text.
- Displays a formatted summary with all information

**Example interaction:**
```
Enter your name: Bob
Enter your age: 28
Enter your city: Boston
Enter your favorite color: blue
Are you a student? (yes/no): no
================================
PERSONAL INFORMATION SUMMARY
================================
Name: Bob
Age: 28
City: Boston
Favorite Color: blue
Student: No
Next year you'll be: 29 years old
================================
```

To match the sample's capitalization, try `.capitalize()` on the student answer. [Type Conversion](../Topic-06-type-conversion/01-type-conversion-lecture.md) shows how to interpret a yes/no answer as a Boolean when you need one.

---

## Challenge Exercises (Optional)

### Challenge 1: Loan Payment Calculator
Ask for loan amount, yearly interest percentage, and a positive number of years. For this simple-interest model, multiply principal by the rate as a decimal and the number of years. Add the interest to the principal and divide by `years * 12`. See Example 20 in the companion script.

### Challenge 2: Menu-Driven Calculator
Ask for two numbers and an operation (`+`, `-`, `*`, `/`). Choose a branch for each operation after [If/Else](../Topic-09-if-else/01-if-else-lecture.md). Use a nonzero divisor when testing division.

### Challenge 3: BMI Calculator
Read weight in kilograms and positive height in meters. Calculate `weight / height ** 2`. Add categories using the cutoffs in [Arithmetic Exercise 8](../Topic-07-arithmetic/03-arithmetic-exercises.md#exercise-8-bmi-calculator) after If/Else.

### Challenge 4: Time Zone Converter
Ask for an hour from `0` to `23` and a signed offset in whole hours. Use the [arithmetic lesson's remainder operator](../Topic-07-arithmetic/01-arithmetic-lecture.md#worked-lesson) to wrap around the clock. Hour `22` with offset `+4` gives `2`.

---

## Tips for Success

1. **Remember:** `input()` always returns strings
2. **Convert:** Use `int()` and `float()` when you need numbers
3. **Test:** Try different inputs to see how your program responds
4. **Format:** Make your output clear and easy to read
5. **Think ahead:** What could go wrong? (User enters wrong type?)

---

## Key Takeaways

After these exercises, you should understand:
- ✅ How to get user input and store it
- ✅ When and how to convert strings to numbers
- ✅ How to combine multiple inputs in one program
- ✅ How to use input in calculations
- ✅ How to make programs interactive and responsive


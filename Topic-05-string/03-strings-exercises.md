# Topic 5: Strings - Exercises

## Overview

These exercises build from simple character access to complex string manipulation. Each exercise uses real-world scenarios where text processing is essential.

Use the [inventory line walkthrough](01-strings-lecture.md#worked-lesson) and [Examples 1–15 and 23](02-strings-examples.py) for slicing, changing case, searching, and splitting. Exercises 8–10 include follow-ups that build on [If/Else](../Topic-09-if-else/01-if-else-lecture.md) and [For Loops](../Topic-12-for-loops/01-for-loops-lecture.md).

---

## Exercise 1: Character Access and Slicing

**Write a program that:**
- Asks the user for a nonempty word
- Displays the first character
- Displays the last character
- Displays the entire word reversed

**Example interaction:**
```
Enter a word: Python
First character: P
Last character: n
Reversed: nohtyP
```

**Concepts:** Indexing, negative indexing, slicing with step

---

## Exercise 2: Name Formatting

**Write a program that:**
- Asks for the user's first and last name (separately)
- Converts names to title case (first letter uppercase)
- Creates and displays a formatted full name

**Example interaction:**
```
Enter first name: john
Enter last name: smith
Formatted name: John Smith
```

**Concepts:** `capitalize()`, string concatenation, `.title()`

---

## Exercise 3: Email Validation

**Write a program that:**
- Asks the user for an email address
- Extracts username and domain from a supplied example with exactly one `@`
- Prints whether the domain contains a dot

**Example interaction:**
```
Enter email: alice@example.com
Username: alice
Domain: example.com
Domain contains a dot: True
```

**Concepts:** Substring search (`in`), `find()`, string slicing

---

## Exercise 4: Text Cleaning

**Write a program that:**
- Asks for a sentence (may have extra spaces)
- Removes leading/trailing spaces
- Converts to lowercase
- Counts the number of words

**Example interaction:**
```
Enter sentence:    Hello World Python   
Cleaned: hello world python
Number of words: 3
```

**Concepts:** `.strip()`, `.lower()`, `.split()`, `len()`

---

## Exercise 5: Text Replacement

**Write a program that:**
- Asks for a sentence
- Asks for a word to replace
- Asks for the replacement word
- Displays the modified sentence. Use `.replace()` to substitute every occurrence of the supplied text, including a match inside a longer word.

**Example interaction:**
```
Enter sentence: The quick brown fox
Word to replace: brown
Replacement word: red
Result: The quick red fox
```

**Concepts:** `.replace()`, string manipulation

---

## Exercise 6: Character Counter

**Write a program that:**
- Asks for a sentence
- Asks for a character to count
- Counts occurrences (case-insensitive)
- Displays the count

**Example interaction:**
```
Enter text: Hello World
Character to count: l
Count: 3
```

**Concepts:** `.lower()`, `.count()`, string methods

---

## Exercise 7: Split a Comma-Delimited Record

**Write a program that:**
- Asks for four comma-separated fields in the order name, age, job, city. Assume the fields contain no commas or quoting.
- Splits it into fields
- Displays each field separately

**Example interaction:**
```
Enter record: Alice,25,Engineer,Boston
Name: Alice
Age: 25
Job: Engineer
City: Boston
```

**Concepts:** `.split()`, indexing lists, string parsing

For quoted fields such as `"Smith, Alice"`, use the `csv` module in [File I/O](../Topic-17-file-io/01-file-io-lecture.md#worked-lesson).

---

## Exercise 8: Password Strength Checker

**Write a program that:**
- Reads a sample string and displays its length and whether the length is at least eight characters
- After [For Loops](../Topic-12-for-loops/01-for-loops-lecture.md), tests individual characters with `.isdigit()` and `.isupper()`. Display `STRONG` only when the length, digit, and uppercase checks all pass.

**Example interaction after the follow-up:**
```
Enter password: MyPass123
✓ Length OK (9 characters)
✓ Contains digits
✓ Contains uppercase
Password Strength: STRONG
```

**Concepts:** `.isdigit()`, `.isupper()`, `len()`, multiple conditions

---

## Exercise 9: Text Statistics

**Write a program that:**
- Asks the user for a sentence with at least one word
- Calculates and displays:
  - Total characters
  - Number of words
  - Average word length
- After [Dictionaries](../Topic-14-dictionaries/01-dictionaries-lecture.md#worked-lesson), count characters that satisfy `.isalpha()` and report the most common letter. If counts tie, report the first of those letters in alphabetical order.

**Example interaction:**
```
Enter text: hello world
Total characters: 11
Number of words: 2
Average word length: 5.0
Letter 'l' appears: 3 times
```

**Concepts:** `.split()`, `.count()`, len(), loops

---

## Exercise 10: Email Address Parser (Advanced)

**Write a comprehensive program that:**
- Asks for an email address
- Checks a simplified rule. Require exactly one `@`, a nonempty username, and nonempty parts on both sides of the final dot in the domain.
- Extracts username, domain name, and TLD
- Creates a formatted display

**Example interaction:**
```
Enter email: john.doe@mail.example.com
Analysis:
  Username: john.doe
  Domain: mail.example.com
  Domain name: mail.example
  TLD: com
  ✓ Passes the simple format check
```

**Concepts:** `.find()`, `.split()`, string slicing, method chaining

Use `rsplit(".", 1)` on the domain so a dot in a subdomain stays in the domain name. Use a conditional to handle an address that fails the checks before unpacking its fields.

---

## Challenge Exercises (Optional)

### Challenge 1: Sentence Reversal
Ask for a sentence. Reverse the order of words (not characters).
```
Input: Hello World Python
Output: Python World Hello
```

### Challenge 2: Acronym Generator
After [For Loops](../Topic-12-for-loops/01-for-loops-lecture.md), split a sentence into words and collect their uppercase first letters.
```
Input: Python Is Great
Output: PIG
```

### Challenge 3: Text Cipher
After For Loops, replace each lowercase ASCII letter with the next one in `"abcdefghijklmnopqrstuvwxyz"`, wrapping `z` to `a`. Preserve other characters. Test both `abc` and `z a`.
```
Input: abc
Output: bcd
```

### Challenge 4: Username Generator
Ask for first and last name. Create usernames (variations with different formats).

---

## Tips for Success

1. A string transformation such as `.lower()` returns text. A query such as `.count()` returns information about the text. Store the result you need.
2. **Use f-strings:** They make output clearer: `f"The answer is {value}"`
3. **Test edge cases:** What if string is empty? What if no match found?
4. Chain string transformations such as `.strip().lower().replace(...)`. Call `.split()` when you are ready for a list of pieces.
5. **Use online resources:** String documentation is your friend

---

## Key Takeaways

After these exercises, you should understand:
- ✅ How to access and extract parts of strings
- ✅ How to use common string methods effectively
- ✅ How to parse and clean user input
- ✅ How to validate text data
- ✅ How to manipulate text for real-world tasks


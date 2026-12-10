# Topic 17: File I/O - Exercises

## Overview

These exercises teach you to read and write files, persist data, and work with structured formats like CSV and JSON. You'll progress from basic file operations to complex data processing pipelines.

Use the [worked CSV and JSON round trip](01-file-io-lecture.md#worked-lesson) for paths, encodings, and quoted fields. [Examples 1–12, 14, and 16](02-file-io-examples.py) show file modes, structured data, byte size, and missing files.

---

## Exercise 1: Create and Write File

**Write a program that:**
- Creates a new file
- Writes multiple lines
- Closes file properly
- Reads back content to verify

**Example:**
```
Created output.txt
Content:
  Hello, World!
  This is line 2
  Final line
```

**Concepts:** File creation, writing, reading back

---

## Exercise 2: Read Entire File

**Write a program that:**
- Reads a UTF-8 `names.txt` containing `"Alice\nBob\nCharlie\nDiana\n"`. Create it with LF line endings to match the sample byte count.
- Displays the whole content, counts lines with `.splitlines()`, and reads the byte size with `Path("names.txt").stat().st_size`

**Example:**
```
File: names.txt
Content:
Alice
Bob
Charlie
Diana
Lines: 4
Size: 24 bytes
```

The four names and four LF line endings each use one byte per ASCII character in UTF-8. A file with CRLF line endings uses two bytes per line ending.

---

## Exercise 3: Read Line by Line

**Write a program that:**
- Opens file
- Reads line by line
- Strips whitespace
- Processes each line
- Shows results

**Example:**
```
Line 1: Alice
Line 2: Bob
Line 3: Charlie
Total: 3 lines
```

**Concepts:** File iteration, `.strip()`, line processing

---

## Exercise 4: Append to File

**Write a program that:**
- Creates initial file
- Appends new content
- Verifies both parts exist
- Shows final content

**Example:**
```
Initial: Alice, Bob
Appended: Charlie, Diana
Final: Alice, Bob, Charlie, Diana
```

**Concepts:** Write mode vs append mode, file preservation

---

## Exercise 5: Write List to File

**Write a program that:**
- Takes list of items
- Writes each to file (one per line)
- Reads back to verify
- Displays with line numbers

**Example:**
```
Items: apple, banana, cherry
File content:
  1: apple
  2: banana
  3: cherry
```

**Concepts:** Writing collections, formatting output

---

## Exercise 6: Parse Delimited Data

**Write a program that:**
- Creates the text fixture shown below
- Reads the header separately and splits each data line on whitespace
- Converts ages to integers, lists the cities, and calculates the average age

**Example:**
```
name age city
Alice 30 Boston
Bob 25 NYC
```

```text
Cities: Boston, NYC
Average age: 27.5
```

**Concepts:** String splitting, parsing, data extraction

---

## Exercise 7: Write and Read JSON

**Write a program that:**
- Creates data structure
- Saves as JSON
- Loads back from JSON
- Verifies data integrity

**Example:**
```
Original: {'name': 'Alice', 'age': 30, 'hobbies': ['reading', 'coding']}
Saved to JSON
Loaded data equals original: True
```

**Concepts:** JSON serialization, JSON deserialization

---

## Exercise 8: Process CSV File

**Write a program that:**
- Reads `scores.csv` using `csv.DictReader` and `newline=""`
- Keeps the quoted name as one field and converts each `score` to an integer
- Reports the average and highest score. Report `No scores` for a file with only the header.

```csv
name,score
"Doe, Alice",85
Bob,92
```

```text
Report: Average: 88.5, Highest: 92
```

**Concepts:** CSV reading, row processing, statistics

---

## Exercise 9: Error Handling

**Write a program that:**
- Attempts to read nonexistent file
- Catches FileNotFoundError
- Provides fallback
- Handles gracefully

**Example:**
```
Trying to read: nonexistent.txt
File not found!
Using default data instead
```

**Concepts:** Try/except, file error handling

---

## Exercise 10: Data Persistence

**Write a program that:**
- Implements simple data persistence
- Saves `{"Alice": 95}` as JSON from `save_scores.py`
- Starts a separate Python process with `load_scores.py` and reads the same data file
- Verifies the loaded score is `95`

**Example:**
```
Session 1: Add Alice (score: 95)
Saved to file
Session 2: Load data
Alice's score: 95 (restored!)
```

**Concepts:** Data persistence, application state

---

## Challenge Exercises (Optional)

### Challenge 1: Log File Analyzer
- Create log file with entries
- Read and parse timestamps
- Filter by date range
- Generate summary statistics
- Create report with trends

### Challenge 2: Data Conversion Tool
- Read CSV file
- Convert to JSON
- Save as JSON
- Verify conversion
- Support bidirectional conversion

### Challenge 3: Configuration Manager
- Read configuration file
- Parse settings
- Support updates
- Save changes back
- Validate configuration values

### Challenge 4: Database Simulator
- Store records in CSV
- Implement add/delete/update
- Search by field
- Sort results
- Generate reports
- Back up data

---

## Tips for Success

1. **Always use with statement:** Ensures files close properly
2. **Handle errors:** Files may not exist or become unavailable
3. **Close before reopening:** Don't open same file twice
4. **Strip whitespace:** Newlines and spaces matter
5. **Backup important files:** Before overwriting, back up originals
6. **Use appropriate formats:** CSV for tables, JSON for nested, text for logs

---

## Key Takeaways

After these exercises, you should:
- ✅ Create, read, and write text files
- ✅ Append to existing files
- ✅ Use with statement for safety
- ✅ Parse and process file data
- ✅ Work with CSV files
- ✅ Work with JSON files
- ✅ Handle file errors gracefully
- ✅ Persist data between runs
- ✅ Process large files efficiently
- ✅ Build data pipelines


# Topic 21 — Debugging and Testing

Reproduce a bug with the smallest input that shows it, trace the execution, and turn the failing case into a test. This topic builds on [Functions](../Topic-16-functions/01-functions-lecture.md) and [Error Handling](../Topic-18-error-handling/01-error-handling-lecture.md).

## Reproduce an incorrect result

The study report includes every session that lasted **at least** 20 minutes. Given `[10, 20, 35]`, the report should total `20 + 35 = 55`. Save the first version below as `sessions.py`. It contains a boundary bug to investigate.

```python
def total_qualifying_minutes(durations, minimum=20):
    total = 0
    for minutes in durations:
        if minutes > minimum:
            total += minutes
    return total


if __name__ == "__main__":
    print(total_qualifying_minutes([10, 20, 35]))
```

Running `python sessions.py` prints `35`. Reduce the input to `[20]`. The expected total is `20`, and the current result is `0`. This case makes the difference visible with one loop iteration. The input is valid Python and there is no traceback because the program completed with an incorrect result.

| Duration | Expected to qualify | Result of `minutes > 20` |
| --- | --- | --- |
| `19` | `False` | `False` |
| `20` | `True` | `False` |
| `21` | `True` | `True` |

An exception gives a different starting point. Read the exception type and message at the bottom of the traceback. Locate the closest frame from your own code and inspect the operands on that line. For a `TypeError` from comparing `"20"` with `20`, check `repr(minutes)` and `type(minutes)`, then trace where the argument entered your program.

## Inspect execution with the debugger

Restore `[10, 20, 35]` in the demo call if you changed it to `[20]`. From the directory containing `sessions.py`, run `python -m pdb sessions.py`. At its initial `(Pdb)` prompt, enter the following commands one at a time.

```text
break sessions.py:4
continue
p minutes, minimum, total
continue
p minutes, minimum, total
p minutes > minimum
quit
```

The breakpoint stops before line 4, the comparison. The first inspection prints `(10, 20, 0)`. Continuing reaches the second iteration, where the values are `(20, 20, 0)`. The last expression prints `False`. In `pdb`, `next` runs the current line and stops on the next line in that frame. `step` can enter a call, and `where` displays the stack. Use `quit` to leave the debugger after collecting the state you need.

## Capture the bug with a test

Save this file as `test_sessions.py` alongside `sessions.py`. Each test calls the public function and compares the returned value with a result computed from the report's requirement.

```python
import unittest

from sessions import total_qualifying_minutes


class SessionTests(unittest.TestCase):
    def test_includes_duration_at_minimum(self):
        self.assertEqual(total_qualifying_minutes([19, 20, 21]), 41)

    def test_empty_input_totals_zero(self):
        self.assertEqual(total_qualifying_minutes([]), 0)

    def test_custom_minimum(self):
        self.assertEqual(total_qualifying_minutes([15, 30], minimum=25), 30)
```

Run the suite before changing the implementation.

```sh
python -m unittest -v
```

`test_includes_duration_at_minimum` fails with `AssertionError: 21 != 41`. Change `minutes > minimum` to `minutes >= minimum` in `sessions.py` and repeat the command. All three tests should pass, and running `sessions.py` should now print `55`. Keep the boundary test so a future change to `>` is caught immediately. The `if __name__ == "__main__"` guard keeps the command-line print separate from imports by the tests.

### Choose tests that would catch different mistakes

| Case | What it checks |
| --- | --- |
| A duration just below, exactly at, and just above the minimum | Inclusion rule at the threshold |
| An empty list | The function's zero result and starting state |
| A different minimum | The parameter affects behavior |
| Running the command-line interface | User-visible output and how it calls the function |

If a function promises a particular exception for invalid input, test it with `with self.assertRaises(ValueError):` and put the call inside that block. Use function tests to check calculations with simple inputs. Add a command-line or file-based test when several pieces need to work together. For file tests, use a temporary directory so each run starts with known data.

**Check your understanding.** A test with `[10, 35]` passes before and after the change. It exercises both outcomes of the comparison and still misses the boundary. Add a case at the threshold when you solve [the debugging and testing exercises](03-debugging-testing-exercises.md). The [runnable examples](02-debugging-testing-examples.py) show the repaired implementation and a test suite you can execute directly.

# Topic 21 — Debugging and Testing Exercises

Run the [example test suite](02-debugging-testing-examples.py) to see a passing boundary test, then use the failure and repair steps from [the lecture](01-debugging-testing-lecture.md#capture-the-bug-with-a-test).

## Exercise 1 — Reproduce a boundary bug

The [locker rule in Topic 8](../Topic-08-comparison/01-comparisons-lecture.md#worked-lesson) allows positive weights up to `5` kg. A buggy version uses `0 < weight < 5`. Write down expected and actual results for `0`, `4.9`, `5`, and `5.1`. Identify the boundary case that shows the bug, then fix the upper comparison.

## Exercise 2 — Trace an accumulator

Copy the broken version of `total_qualifying_minutes` from [the lecture](01-debugging-testing-lecture.md). With a breakpoint before the comparison, record the values of `minutes`, `minimum`, and `total` for each iteration with `[20, 10, 35]`. Compare the final value with the expected `55` and identify the first iteration where the state differs from your prediction.

## Exercise 3 — Write a regression test

Put your shipping rule in `fits_locker(weight)` and write `unittest` cases for zero and for just below, at, and just above the upper limit. Temporarily restore `<` at the upper limit and confirm that the boundary case fails. Restore `<=` and verify that the suite passes.

## Exercise 4 — Test an error promised by a function

Make `parse_whole_minutes(text)` return a nonnegative integer or raise `ValueError`. Test `"0"`, `" 25 "`, `"-1"`, and `"oops"`. Use `assertRaises` on the bad cases. Include a test name that distinguishes invalid text from a valid integer outside the accepted range.

## Challenge — Test a small report end to end

Write a report that reads one duration per line and produces a total. Test it using a temporary directory. Include an empty file and a file with `10`, `20`, and `35` on separate lines. For a 20-minute minimum, the totals should be `0` and `55`. Decide how the report handles invalid lines and write a test for that contract.

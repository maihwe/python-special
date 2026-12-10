# Study Minutes

A sample distribution for the packaging lecture. It totals one or more nonnegative study session durations given in whole minutes.

After installing the wheel, run the `study-minutes` command from the environment where you installed it.

```sh
study-minutes 15 30
```

```text
Total: 45 minutes
```

The package also exposes the calculation to Python callers.

```python
from study_minutes import total_minutes

print(total_minutes([15, 30]))  # 45
```

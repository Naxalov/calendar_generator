# Tutorial: Building a Calendar Generator in Python

## Introduction: Concept of the Calendar Generator

Before diving into the code, let's understand the goal. We want to create a Command Line Interface (CLI) tool that prints a monthly calendar.

A visual representation of a month typically consists of:
1.  **Header:** The name of the month and the year.
2.  **Weekday Labels:** Monday through Sunday (e.g., Mo, Tu, We...).
3.  **Grid of Dates:** Numbers 1 through 30/31 (or 28/29) arranged so they fall under the correct day of the week.

The challenge lies in:
*   Knowing which day of the week the 1st of the month falls on (Monday? Friday?).
*   Knowing how many days are in that specific month.
*   Formatting the output so the columns align perfectly.

This tutorial tracks the evolution of a Python script designed to solve these challenges, step-by-step.

---

## Step 1: The Basic Grid

**Commit:** `Initial commit: Add simple monthly calendar generator`

The project started with a very simple goal: print numbers 1 to 31 in a grid format to mimic a month.

### Subtasks and Implementation:

1.  **Initialize a loop for the range of days:** Iterate from 0 to 30 to represent 31 days.
    ```python
    for i in range(31):
        print(i + 1)
    ```

2.  **Implement line breaks every seven days:** Use the modulo operator to start a new row for each week.
    ```python
    for i in range(31):
        if i % 7 == 0:
            print()
        print(i + 1, end=' ')
    ```

3.  **Add padding for single-digit numbers:** Manually add a leading space for numbers less than 10 to keep columns aligned.
4.  **Print the current day number:** Combine everything into the final basic loop.
    ```python
    for i in range(31):
        if i % 7 == 0:
            print()
        if i < 9:
            print(' ', end='')
        print(i + 1, end=' ')
    ```

**Key Concepts:**
*   **Modulo Operator (`%`):** Used `i % 7 == 0` to trigger a newline every 7 days, creating the weekly row structure.
*   **Trailing `end=' '`:** Prevents `print()` from adding a newline after every number, allowing us to build the row horizontally.

---

## Step 2: Adding Context

**Commit:** `Add printing of month and weekday headers`

To make the grid recognizable as a calendar, we added headers.

```python
print("Month")
print("Mo Tu We Th Fr Sa Su")
for i in range(31):
    # ... (loop logic)
```

**Improvement:**
*   The output now explicitly labels the grid, providing a visual reference for the days of the week.

---

## Step 3: Handling Alignment and Variable Lengths

**Commit:** `Refactor calendar generation to support variable start day and month length`

A real calendar doesn't always start on Monday, nor does every month start on the first column. We introduced variables to handle this.

```python
first_day = 4  # 0=Mo, 1=Tu, ..., 6=Su
days_in_month = 31

print("Month")
print("Mo Tu We Th Fr Sa Su")
for i in range(1, days_in_month+1):
    day_of_week = (first_day + i - 1) % 7
    if i == 1:
        print('   ' * first_day, end='')  # Indent first week
    if day_of_week == 0 and i != 1:
        print()
    print(f"{i:2}", end=' ')
```

**Key Concepts:**
*   **Offset Logic:** `first_day` determines how many empty slots to print before day 1.
*   **String Multiplication:** `'   ' * first_day` creates the initial indentation efficiently.
*   **f-strings:** `f"{i:2}"` handles the number formatting automatically, replacing the manual `if i < 9` check.

---

## Step 4: Making it Dynamic (Current State)

**Commit:** `Use current date for first day and add month lengths`

Hardcoding the start day isn't practical. We started importing the `datetime` module to fetch real data and prepared a dictionary for month lengths.

```python
import datetime

current_date = datetime.datetime.now()
# Dynamically find the weekday of the 1st of the current month
first_day = current_date.replace(day=1).weekday() 

# Dictionary for month lengths
end_of_month = {
    "December": 31,
    "January": 31,
    "February": 29,
    "March": 31,
    "April": 30,
    "May": 31,
    "June": 30,
    "July": 31,
    "August": 31,
    "September": 30,
    "October": 31,
    "November": 30
}

# ... (rest of the print logic)
```

**Current Status & Next Steps:**
*   **Dynamic Start:** The script now automatically calculates the correct starting day of the week for the current month.
*   **Data Structure:** We have a dictionary `end_of_month` ready to be used.
*   **Next Task:** Currently, `days_in_month` is undefined. The next step is to retrieve the correct number of days from `end_of_month` based on the current month name.

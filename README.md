# Frequency Counter

## Every day

- **Predict first.** In `01` and `02`, write your prediction in the file before you run anything.
- **Rule slot.** `02` ends with `# Rule:`. Write the rule in your own words when the class stamps it.
- **Notes before code.** In every problem file, fill in every line of Student Notes before you write the function.
- **Extra.** Modify 2 and 3 in `03`, and files marked _extra_, are for when you finish early or for practice outside class.
- **Stuck rule.** After 5 minutes or two different tries, ask for help. Bring the line, your prediction, what actually happened, and what you tried.
- **Check-ins.** ✅ means show an instructor before you move on.

## The labels

These are the labels from the accumulator and find problems. Today you'll add a sixth row.

| Label           | Input items you can find in the output                 | Starting value                                                | Update line                                    |
| --------------- | ------------------------------------------------------ | ------------------------------------------------------------- | ---------------------------------------------- |
| **filter**      | some of them, unchanged                                | empty: `[]` or `""`                                           | add the item                                   |
| **transform**   | all of them, each changed                              | empty: `[]` or `""`                                           | add the changed item                           |
| **best so far** | exactly one, unchanged                                 | the first item                                                | replace the accumulator when an item is better |
| **reduce**      | none, because they were combined into a new value      | a value that doesn't change the answer, such as `0` for a sum | combine the item with the accumulator          |
| **find**        | exactly one, unchanged, or its position, or True/False | none: return from inside the loop                             | return as soon as an item matches; the not-found return goes after the loop |
| **tally**       |                                                        |                                                               |                                                |

## Student Notes

Same lines as the find problems.

## Day 1: Count every item

**Today you'll** count how many times each item appears in a list.

- `01_orders.py`
- `02_orders.py` ✅
- `03_orders.py`
- `04_count_genres.py` ✅
- `05_same_letters.py` _extra_
- `06_first_unique.py` _extra_

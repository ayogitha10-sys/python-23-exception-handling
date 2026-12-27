# 23 · Exception handling

Read a zero-based list position safely. Return Missing if the index is out of range. Python negative indices are allowed.

## Worked example

```python
solve([4, 7], 1)
```

The function returns `7`.

Counting starts at zero. Index 1 selects the second item, 7. Index 3 would require a fourth item.

## Walk through the code

[solution.py](solution.py) explains each step in a comment. The example at the bottom runs when you start the file.

```python
# Define a function called solve. Its inputs are items, index.
def solve(items, index):
    # Attempt a lookup that may fail.
    try:
        # Return the item immediately if the index exists.
        return items[index]
    # Handle only the error caused by an unavailable position.
    except IndexError:
        # Give the caller a clear fallback.
        return "Missing"


# Run the example only when this file is executed directly.
if __name__ == "__main__":
    # Show the answer. Change this input to practice.
    print(solve([4, 7], 1))
```

## Try it yourself

1. What will `solve([4], 3)` return?
2. What does index -1 select in a nonempty list?

<details>
<summary>Check your answers</summary>

1. `'Missing'`
2. The last item.

</details>

## Run locally

Open a terminal in this folder with Python 3 installed. No extra packages are needed.

```bash
python solution.py
python test_solution.py
```

The first command prints `7`. The second runs [three checks](test_solution.py). In Jupyter, paste the solution into one cell and press **Shift + Enter**. Change the final example to test another input.

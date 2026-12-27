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

from goto import goto, label

def example_function():
    i = 0
    label .start_loop
    if i >= 5:
        goto .end_loop
    print(f"Current value: {i}")
    i += 1
    goto .start_loop
    label .end_loop
    print("Loop finished.")

example_function()
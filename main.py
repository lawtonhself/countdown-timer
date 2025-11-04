# https://pynative.com/python-basic-exercise-for-beginners/
# Exercise 23: Create a simple countdown timer using a while loop.
"""
Write a code to create a simple countdown timer of 5 seconds using a while loop.

Once the timer finishes (when the remaining time reaches zero), print a “Time’s up!” message.

Expected Output:

Time remaining: 5 seconds
Time remaining: 4 seconds
Time remaining: 3 seconds
Time remaining: 2 seconds
Time remaining: 1 seconds
Time's up!
"""
import time


def countdown_timer(t):
    """
    uses the time.sleep method from imported time library to wait 1 second
    between each print until t reaches 0.
    """
    while t > 0:
        print(f"Time remaining: {t} seconds")
        time.sleep(1)
        t -= 1
    print("Time's up!")


TIME = 5
countdown_timer(TIME)

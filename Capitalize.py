#!/bin/python3

import math
import os
import random
import re
import sys

# Complete the solve function below.
def solve(s):
    words = s.split(" ")
    capital_words = [word.capitalize() for word in words]
    result = " ".join(capital_words)
    return result

if __name__ == '__main__':
    s = input()
    result = solve(s)
    print(result)
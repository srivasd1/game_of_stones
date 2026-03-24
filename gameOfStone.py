#!/bin/python3

import math
import os
import random
import re
import sys

def gameOfStones(n):
    # Write your code here
    moves = [2, 3, 5]
    dmove = [False]*(n+1)
    for i in range(1, n+1):
        for move in moves:
            if(i - move) >=0 and dmove[i - move]==False:
                dmove[i]=True
                break
    return "First" if dmove[n] else "Second"
if __name__ == '__main__':
	print("Enter the number of stones:")
	t = int(input())
	print(f"The {gameOfStones(t)} player won the game !")

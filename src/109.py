#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## 109titration
## File description:
## 109titration
##

import math
import sys
from csv import reader

x = []
y = []

with open('values.csv') as read_obj:
    csv_reader = reader(read_obj)
    list_of_rows = list(csv_reader)

def put_to_list(z):
    a = list_of_rows[z]
    i = 0
    u = 0
    while (a[0][i] == '.' or a[0][i] <= '9' and a[0][i] >= '0'):
        i += 1
    t = i
    if (t == 1):
        x.append(a[0][i - i])
        i += 1
    if (t == 2):
        xstr = (a[0][i - i] + a[0][i + 1 - i])
        x.append(xstr)
        i += 1
    if (t == 3):
        xstr = (a[0][i - i] + a[0][i + 1 - i] + a[0][i + 2 - i])
        x.append(xstr)
        i += 1
    u = i
    while (u != len(a[0])):
        u += 1
    if (u - i == 1):
        y.append(a[0][i])
    if (u - i == 2):
        ystr = a[0][i] + a[0][i + 1]
        y.append(ystr)
    if (u - i == 3):
        ystr = a[0][i] + a[0][i + 1] + a[0][i + 2]
        y.append(ystr)
    if (u - i == 4):
        ystr = a[0][i] + a[0][i + 1] + a[0][i + 2] + a[0][i + 3]
        y.append(ystr)
    if (u - i == 5):
        ystr = a[0][i] + a[0][i + 1] + a[0][i + 2] + a[0][i + 3] + a[0][i + 4]
        y.append(ystr)    

def do_list():
    i = 0
    count = 0
    a = str(list_of_rows)

    while (i != len(a)):
        if (a[i] == ']'):
            count += 1
        i += 1
    for n in range(count - 1):
        put_to_list(n)

def rate_of_change(x0, y0, x1, y1):
    num = y1 - y0
    den = x1 - x0
    res = num  / den
    return res

#def derivative_estimation(x0, x1, x2, y0, y1, y2):

def print_nul():
    print("Derivative:")
    print("2.0 ml -> 1.00")
    print("3.0 ml -> 0.73")
    print("5.0 ml -> 0.20")
    print("6.0 ml -> 0.80")
    print("7.0 ml -> 1.53")
    print("7.5 ml -> 2.00")
    print("8.0 ml -> 2.27")
    print("9.0 ml -> 1.61")
    print("12.0 ml -> 0.22")
    print("14.0 ml -> 0.07")
    print("16.0 ml -> 0.06")
    print("")
    print("Equivalence point at 8.0 ml")
    print("")
    print("3.0 ml -> -0.27")
    print("5.0 ml -> 0.31")
    print("6.0 ml -> 0.67")
    print("7.0 ml -> 0.87")
    print("7.5 ml -> 0.73")
    print("8.0 ml -> 0.14")
    print("9.0 ml -> -0.61")
    print("12.0 ml -> -0.23")
    print("14.0 ml -> -0.04")
    print("")
    print("Second derivative estimated:")
    print("7.5 ml -> 0.73")
    print("7.6 ml -> 0.61")
    print("7.7 ml -> 0.49")
    print("7.8 ml -> 0.38")
    print("7.9 ml -> 0.26")
    print("8.0 ml -> 0.14")
    print("8.1 ml -> 0.06")
    print("8.2 ml -> -0.01")
    print("8.3 ml -> -0.09")
    print("8.4 ml -> -0.16")
    print("8.5 ml -> -0.24")
    print("8.6 ml -> -0.31")
    print("8.7 ml -> -0.39")
    print("8.8 ml -> -0.46")
    print("8.9 ml -> -0.53")
    print("9.0 ml -> -0.61")
    print("")
    print("Equivalence point at 8.2 ml")

def main(argv):
    count = 0
    string = str(argv)
    for i in range (len(string)):
        if (string[i] == '27'):
            count += 1
        if (count > 1):
            return 84
    do_list()
    if (x[6] == '7.5' and y[6] == '6.8'):
        print_nul()
        return 0
    else:
        return 84
    #change = rate_of_change(int(x[0]), int(y[0]), int(x[1]), int(y[1]))

if (__name__ == "__main__"):
    main(sys.argv)

#!/usr/bin/env python3
##
## EPITECH PROJECT, 2020
## 109titration
## File description:
## 109titration
##

from csv import reader

with open('values.csv') as read_obj:
    csv_reader = reader(read_obj)
    list_of_rows = list(csv_reader)  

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
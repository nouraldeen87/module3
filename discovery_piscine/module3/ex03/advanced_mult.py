#!/usr/bin/python3
for table in range(11):
    print(f"Table of {table}:", end="")
    for mult in range(11):
        print(f" {table * mult}", end="")
    print()

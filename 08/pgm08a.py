#!/usr/bin/env python3
seed = "abcde"
start = 60
length = 8
seed = "nctkdbwv"
start = 1313
length = 16

rev = lambda x: x[::-1]

if __name__ == '__main__':
    pw = seed
    i = 1
    while(len(pw) < start + length):
        add = pw[i - 1: i - 1 + i]
        pw += rev(add)
        # print(i,add, pw)
        i += 1

    print(pw[start - 1: start -1 + length])

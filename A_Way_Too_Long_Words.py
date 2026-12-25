
import sys

def solve(s:str):
    # findout the total length of words
    num = len(s)
    # extract first and last char from string
    if num>10:
        firstword = s[0]
        lastword = s[-1]
        totallens = num-2

        # combine all first+num-2+last char string
        print(f"{firstword}{totallens}{lastword}")
    else:
        print(s)
def main():
    n= int(input())


    for _ in range(n):
        s = input().strip()
        solve(s)

if __name__=="__main__":
    main()
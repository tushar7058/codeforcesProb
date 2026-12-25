import sys

input = sys.stdin.readline


def solve():
    str1 = input().strip().lower()
    str2 = input().strip().lower()

    for i in range(len(str1)):

        if str1[i]<str2[i]:
            print(-1)
            return
        elif str1[i]>str2[i]:
            print(1)
            return

    # if all equals rreturn 0
    print(0)

        

if __name__ == "__main__":
    # t = int(input())
    # for _ in range(t):
        solve()
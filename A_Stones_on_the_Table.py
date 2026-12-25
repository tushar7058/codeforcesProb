import sys

input = sys.stdin.readline


def solve():
    # Read the number of stones
    n = int(input())

    # # Read the stone colors
    s = input().strip()

    count = 0

     # Traverse from index 1 to n-1
    for i in range(1, n):

        # Compare current and previous stone
        if s[i] == s[i - 1]:
            count += 1

    # Print minimum number of stones to remove
    print(count)

if __name__ == "__main__":
    solve()

import sys

input = sys.stdin.readline


def solve():
    result = input().strip()   

    if result:
        # Check if the first letter is already uppercase
        if result[0].isupper():
            print(result)
        else:
            # Capitalize the first letter and keep the rest unchanged
            print(result[0].upper()+result[1:])


if __name__ == "__main__":
    solve()
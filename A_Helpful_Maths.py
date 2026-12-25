
import sys

def solve(s: str) -> str:
    nums = s.split("+")
    nums.sort()
    print("+".join(nums))


if __name__ == "__main__":
    s = sys.stdin.readline().strip()
    solve(s)

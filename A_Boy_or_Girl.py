import sys

input = sys.stdin.readline

def solve():
    username = input().strip()
    sset =set()
    # Store unique characters
    for i in range(len(username)):
        sset.add(username[i])
        
      # Count distinct characters
    count = len(sset)

    if count%2 == 0:
        print("CHAT WITH HER!")
    else:
        print("IGNORE HIM!")


if __name__ == "__main__":
    # t = int(input())
    # for _ in range(t):
        solve()
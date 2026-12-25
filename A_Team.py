def solve():
    # reading the num of problem
    n = int(input())
    # counter for count
    count = 0
    # iterate through problem
    for _ in range(n):
        a ,b,c = map(int,input().split())
        # check their sum 
        if a+b+c >=2:
            count+=1

    print(count)

if __name__ == "__main__":
    solve()
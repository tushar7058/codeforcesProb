import sys
import math
def solve(n, m, a):
    length_tiles = math.ceil(n / a)
    width_tiles = math.ceil(m / a)

    result = length_tiles * width_tiles
    print(result)
    
if __name__=="__main__":
    n ,m ,a = map(int , sys.stdin.readline().split())
    solve(n , m ,a)
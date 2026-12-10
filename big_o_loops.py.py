# 1. 把清單裡的數字全部加起來
def total(nums):
    s = 0
    for x in nums:
        s += x
    return x
#Big-O: ?

# 2. 只看清單的前 3 個數字
def first_three(nums):
    for i in range(3):
        print(nums[i])
#Big-O: ?

# 3. 找出所有「兩兩配對」
def all_pairs(nums):
    for a in nums:
        for b in nums:
            print(a,b)
#Big-O: ?

# 4. 一直除以2，直到只剩1
def halve(n):
    steps = 0
    while n > 1:
        n = n // 2
        steps += 1
    return steps
#Big-O: ?

# 5. 先跑完清單A，再跑清單B
def print_both(a,b):
    for x in a:
        print(x)
    for y in b:
        print(y)
#Big-O: ?
def digits(n):
    lst = []
    num = n
    while num != 0:
        lst.append(num % 10)
        num = num // 10
    lst.reverse()
    return lst

# print(digits(123))
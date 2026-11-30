import ex8_18_m1 as M1


def is_armstrong(n):
    lst = M1.digits(n)
    total = 0
    for i in range(0, len(lst)):
        total += lst[i] ** len(lst)
    # print(total)
    if(total == n):
        return True
    else:
        return False


# print(is_armstrong(153))

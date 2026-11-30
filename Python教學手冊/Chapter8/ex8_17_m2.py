import ex8_17_m1 as M1


def is_harshad(n):
    num = n
    cnt = M1.sum_of_digits(n)
    total = 0
    for i in range(0, cnt):
        total += n % 10
        n = n // 10

    if(num % total == 0):
        return True
    else:
        return False


# print(is_harshad(18))

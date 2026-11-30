def sum_of_digits(n):
    # 判斷幾位數
    cnt = 0
    while True:
        n = n // 10
        if n == 0:
            break
        else:
            cnt += 1
    return cnt + 1


# print(sum_of_digits(11))

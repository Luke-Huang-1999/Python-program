import ex8_17_m2 as M2


lst = []
for i in range(1, 101):
    if M2.is_harshad(i):
        lst.append(i)

print(lst)